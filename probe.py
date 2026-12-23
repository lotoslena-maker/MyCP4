"""Check the current checkpoint; real stdio MCP at CP1–CP4."""
import asyncio
import json
from pathlib import Path
import sys
from fresh_imports import refresh_project_modules

ROOT = Path(__file__).resolve().parent
SPEC = json.loads((ROOT / "expected.json").read_text(encoding="utf-8"))


def matches(result, expected):
    assert isinstance(result, dict), "Expected a structured result"
    for key, value in expected.items():
        assert result.get(key) == value, f"{key}: expected {value!r}; got {result.get(key)!r}"


def plain():
    refresh_project_modules()
    import functions
    for check in SPEC["checks"]:
        fn = getattr(functions, check["name"])
        matches(fn(**check["valid"]), check["expected"])
        try:
            fn(**check["invalid"])
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid input was accepted")
        matches(fn(**check["valid"]), check["expected"])


async def real():
    from mcp import Client, StdioServerParameters
    async with asyncio.timeout(45):
        async with Client(StdioServerParameters(command=sys.executable, args=["server.py"], cwd=str(ROOT))) as client:
            catalogue = await client.list_tools()
            assert {tool.name for tool in catalogue.tools} == {check["name"] for check in SPEC["checks"]}
            for check in SPEC["checks"]:
                result = await client.call_tool(check["name"], check["valid"])
                assert not result.is_error, check["name"]
                matches(result.structured_content, check["expected"])
                invalid = await client.call_tool(check["name"], check["invalid"])
                assert invalid.is_error, "Invalid input was accepted"
                recovery = await client.call_tool(check["name"], check["valid"])
                assert not recovery.is_error
                matches(recovery.structured_content, check["expected"])


if __name__ == "__main__":
    if SPEC["checkpoint"] == 0:
        plain()
        print("PASS: plain Python function checks; no MCP execution.")
    else:
        asyncio.run(real())
        print(f'PASS: {len(SPEC["checks"])} real MCP tools, invalid-input rejection and recovery.')
