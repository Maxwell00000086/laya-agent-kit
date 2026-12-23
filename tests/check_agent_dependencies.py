"""Check the installer contract and MCP registration without loading model weights (Python 3.11+)."""
import asyncio
from pathlib import Path
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "agent-kit/src"))


def project(directory):
    with (directory / "pyproject.toml").open("rb") as stream:
        return tomllib.load(stream)["project"]


def main():
    requirements = project(ROOT / "agent-kit")["dependencies"]
    local_engine = "laya==" + project(ROOT)["version"]
    codex = (ROOT / "requirements-codex.txt").read_text(encoding="utf-8").splitlines()
    mcp_pin, = [line.strip() for line in codex if line.startswith("mcp==")]
    for pin in (local_engine, mcp_pin):
        if pin not in requirements:
            raise RuntimeError(f"Agent Kit dependencies must include {pin} for joint installation")

    from laya_agent_kit.server import server

    names = {tool.name for tool in asyncio.run(server.list_tools())}
    missing = {"laya_status", "laya_judge", "laya_rank_passages"} - names
    if missing:
        raise RuntimeError(f"Missing MCP tools: {sorted(missing)}")
    print("Local package pins and MCP registration verified")


if __name__ == "__main__":
    main()
