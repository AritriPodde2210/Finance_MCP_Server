import asyncio
import json

from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport


async def main():
    print(" Starting Finance MCP Client...")

    # Create stdin/stdout transport
    transport = PythonStdioTransport(script_path="finance_server.py")

    # Create client with transport
    client = Client(transport=transport)

    # Connect to server
    async with client:
        print("Connected to Finance MCP Server\n")

        # List available tools
        tools = await client.list_tools()
        print(" Tools:", [tool.name for tool in tools])

        # Example: call tool
        print("\n Calling fetch_news...\n")
        result = await client.call_tool("fetch_news", {"ticker": "AAPL"})

        print("\n RESULT:")
        print(json.dumps(result.data, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
