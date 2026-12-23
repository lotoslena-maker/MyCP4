"""Print actual discovered names and descriptions; run with the local venv."""
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main():
    root = Path(__file__).resolve().parent
    async with asyncio.timeout(45):
        async with Client(StdioServerParameters(command=sys.executable, args=["server.py"], cwd=str(root))) as client:
            catalogue = await client.list_tools()
            for tool in catalogue.tools:
                print(f"{tool.name}: {tool.description}")

if __name__ == "__main__":
    asyncio.run(main())
