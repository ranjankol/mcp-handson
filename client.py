from mcp import ClientSession,StdioServerParameters,types
from mcp.client.stdio import stdio_client
import asyncio
import traceback

server_params = StdioServerParameters(
    command="uv", args=["run", "weather.py"])

async def run():
    try:
        print("Starting client...")
        async with stdio_client(server_params) as (read, write):
            print("Client connected,creating ClientSession...")
            # Call the get_weather tool with a sample location
            async with ClientSession(read, write) as session:
                print("Initializing session")
                await session.initialize()
                print("List tool...")
                tools = await session.list_tools()
                print("Tools available:", tools)
                # Call the get_weather tool with a sample location
                result = await session.call_tool("get_weather", arguments={"location": "New York"})
                print("Weather result:", result)
    except Exception as e:
        print("An error occurred:", e)
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(run())