"""
Phase 8: StateFold MCP Tool Server.
Exposes `statefold_fold` to any MCP-compatible IDE/agent.
"""
import json
import sys
from pathlib import Path

import httpx
from mcp.server.fastmcp import FastMCP

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

mcp = FastMCP("statefold")
STATEFOLD_URL = "http://127.0.0.1:7870/v1/statefold"


@mcp.tool()
def statefold_fold(
    raw_context: str,
    query: str,
    current_state: list[str] | None = None,
    tools: list[str] | None = None,
    domain: str = "general",
) -> str:
    """Fold raw context into minimal state delta + compressed fold + route decision."""
    payload = {
        "raw_context": raw_context,
        "query": query,
        "current_state": current_state or [],
        "tools": tools or [],
        "domain": domain,
    }
    resp = httpx.post(STATEFOLD_URL, json=payload, timeout=30.0)
    resp.raise_for_status()
    return json.dumps(resp.json(), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    mcp.run()
