from src.regular_expression_mcp.server import mcp

async def main():
    from fastmcp import Client
    async with Client(mcp) as client:
        toc = await client.read_resource("regex://illustrations/toc")
        print(toc)
        content = await client.read_resource("regex://断言/illustrations")
        print(content)

if __name__ == "__main__":
    mcp.run()    # import asyncio
    # asyncio.run(main())

