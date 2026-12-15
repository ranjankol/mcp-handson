import os as system_os
from mcp import ClientSession,StdioServerParameters, os,types
from mcp.client.stdio import stdio_client
import asyncio
import traceback

server_params = StdioServerParameters(
    command="npx", 
    args=["-y", "@openbnb/mcp-server-airbnb","--ignore-robots-txt"],
    env={
        "PATH":system_os.environ["PATH"],
        "npm_config_registry": "https://registry.npmjs.org/"
    })

async def run():
    try:
        print("Starting client...")
        async with stdio_client(server_params) as (read, write):
            print("Client connected,creating ClientSession...")
            # Call the airbnb_search tool with a sample location
            async with ClientSession(read, write) as session:
                print("Initializing session")
                await session.initialize()
                print("List tool...")
                tools = await session.list_tools()
                print("Tools available:", tools)
                # Call the airbnb_search tool with a sample location
                result = await session.call_tool("airbnb_search", arguments={"location": "Kolkata"})
                print("airbnb_search result:", result)
    except Exception as e:
        print("An error occurred:", e)
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(run())