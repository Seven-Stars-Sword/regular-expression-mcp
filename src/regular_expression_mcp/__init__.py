import asyncio
from .server import mcp

def main():
    asyncio.run(mcp.run())

if __name__ == "__main__":
    main()