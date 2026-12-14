#!/usr/bin/env python3
"""
Live Step-by-Step FigCraft Streamer (`stream_build.py`)
Portable FigCraft MCP streamer supporting node.create, node.set, bool.subtract,
image.place, proto.interaction.add, nested children, and $ref back-references.

Usage:
  python stream_build.py --commands commands.json --port 9123 --delay-ms 45
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path


def find_figcraft_cli():
    if os.environ.get("FIGCRAFT_CLI"):
        return os.environ["FIGCRAFT_CLI"]
    found = shutil.which("figcraft-cli") or shutil.which("figcraft-cli.exe")
    if found:
        return found
    for cand in (
        r"C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe",
        str(Path.home() / "AppData" / "Local" / "ArtCraft" / "FigCraft" / "figcraft-cli.exe"),
        "/Applications/FigCraft.app/Contents/MacOS/figcraft-cli",
        "/usr/local/bin/figcraft-cli",
    ):
        if Path(cand).exists():
            return cand
    return "figcraft-cli"


FIGCRAFT_CLI = find_figcraft_cli()


def resolve_refs(obj, refs: dict):
    if isinstance(obj, dict):
        if "$ref" in obj:
            ref_name = obj["$ref"]
            val = refs.get(ref_name)
            if val is None:
                return obj
            field = obj.get("field")
            if field:
                cur = val
                for part in str(field).split("/"):
                    if isinstance(cur, list):
                        cur = cur[int(part)]
                    elif isinstance(cur, dict):
                        cur = cur.get(part)
                    else:
                        return obj
                return cur
            return val.get("id") if isinstance(val, dict) and "id" in val else val
        return {k: resolve_refs(v, refs) for k, v in obj.items()}
    if isinstance(obj, list):
        return [resolve_refs(v, refs) for v in obj]
    return obj


class FigCraftSession:
    def __init__(self, port: int):
        startupinfo = None
        if os.name == "nt":
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        self.proc = subprocess.Popen(
            [FIGCRAFT_CLI, "mcp", "--attach", str(port)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
            startupinfo=startupinfo,
        )
        self.req_id = 0
        self._rpc(
            "initialize",
            {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "uiskill-sugeng-streamer", "version": "2.0"},
            },
        )
        self._notify("notifications/initialized", {})

    def _notify(self, method: str, params: dict):
        msg = json.dumps({"jsonrpc": "2.0", "method": method, "params": params}) + "\n"
        self.proc.stdin.write(msg)
        self.proc.stdin.flush()

    def _rpc(self, method: str, params: dict):
        self.req_id += 1
        rid = self.req_id
        msg = json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}) + "\n"
        self.proc.stdin.write(msg)
        self.proc.stdin.flush()
        while True:
            line = self.proc.stdout.readline()
            if not line:
                err = self.proc.stderr.read()
                raise RuntimeError(f"FigCraft CLI EOF during {method}: {err}")
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
            except json.JSONDecodeError:
                continue
            if data.get("id") == rid:
                if "error" in data:
                    raise RuntimeError(f"RPC error: {data['error']}")
                return data.get("result", {})

    def call_tool(self, name: str, arguments: dict):
        res = self._rpc("tools/call", {"name": name, "arguments": arguments})
        texts = [c.get("text", "") for c in res.get("content", []) if c.get("type") == "text"]
        combined = "\n".join(texts).strip()
        if res.get("isError"):
            raise RuntimeError(combined or f"Tool {name} error")
        try:
            return json.loads(combined)
        except Exception:
            return {"raw": combined}

    def close(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=2)
        except Exception:
            pass


def main():
    parser = argparse.ArgumentParser(description="Stream FigCraft UI commands live step-by-step.")
    parser.add_argument("--commands", required=True, help="Path to JSON file containing list of commands or {commands:[...]}")
    parser.add_argument("--port", type=int, default=9123, help="FigCraft --control port (default 9123)")
    parser.add_argument("--delay-ms", type=int, default=55, help="Delay between visual steps in ms (default 55)")
    parser.add_argument("--no-select", action="store_true", help="Skip live selection highlight per step")
    args = parser.parse_args()

    raw = json.loads(Path(args.commands).read_text(encoding="utf-8"))
    commands = raw.get("commands") if isinstance(raw, dict) else raw
    if not isinstance(commands, list):
        raise ValueError("Commands JSON must be a list or {commands: [...]}")

    sess = FigCraftSession(args.port)
    refs: dict = {}
    created_ids = []
    delay = max(0.0, args.delay_ms / 1000.0)

    try:
        for idx, step in enumerate(commands):
            cmd = step.get("command")
            params = resolve_refs(step.get("params") or {}, refs)
            as_key = step.get("as")

            if cmd == "node.create":
                res = sess.call_tool("create_node", params)
            elif cmd == "node.set":
                ids = params.get("ids")
                props = {k: v for k, v in params.items() if k != "ids"}
                res = sess.call_tool("set_properties", {"ids": ids, "props": props})
            elif cmd == "edit.delete":
                res = sess.call_tool("run_command", {"command": "edit.delete", "params": params})
            else:
                res = sess.call_tool("run_command", {"command": cmd, "params": params})

            if as_key:
                refs[as_key] = res
            if isinstance(res, dict) and "id" in res:
                created_ids.append(res["id"])
                if not args.no_select and cmd in ("node.create", "image.place", "bool.subtract"):
                    try:
                        sess.call_tool("select", {"ids": [res["id"]]})
                    except Exception:
                        pass

            if delay > 0 and idx < len(commands) - 1:
                time.sleep(delay)

        summary = {
            "status": "success",
            "steps_executed": len(commands),
            "created_count": len(created_ids),
            "root_id": created_ids[0] if created_ids else None,
            "refs": {k: (v.get("id") if isinstance(v, dict) else v) for k, v in refs.items()},
        }
        print(json.dumps(summary, indent=2))
    finally:
        sess.close()


if __name__ == "__main__":
    main()
