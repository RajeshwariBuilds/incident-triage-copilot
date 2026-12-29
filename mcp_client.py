
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    server_params = StdioServerParameters(
        command="python",
        args=["mcp_servers/incident_server.py"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("\n===== MCP SERVER CONNECTED =====")

            # Discover available tools
            tools = await session.list_tools()

            print("\nAvailable MCP Tools:")

            for tool in tools.tools:
                print("-", tool.name)

            # Test 1: Get incident details
            print("\n===== INCIDENT DETAILS =====")

            result = await session.call_tool(
                "get_incident_details",
                {"incident_id": "INC001"}
            )

            for content in result.content:
                if hasattr(content, "text"):
                    print(content.text)

            # Test 2: Get service incidents
            print("\n===== DATABASE SERVICE INCIDENTS =====")

            result = await session.call_tool(
                "get_service_incidents",
                {"service_name": "Database"}
            )

            for content in result.content:
                if hasattr(content, "text"):
                    print(content.text)


if __name__ == "__main__":
    asyncio.run(main())
