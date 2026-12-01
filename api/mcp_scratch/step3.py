import asyncio
from pathlib import Path

from app.core.config import get_settings
from app.llm.models import get_chat_model
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage

# async def main():
#     async with MCPAdapter(Path("orders_server.py")) as mcp:
#         tools = await mcp.list_tools()
#         for tool in tools:
#             print(tool.name)


# async def main():
#     async with MCPAdapter(Path("orders_server.py")) as mcp:
#         tools = {tool.name: tool for tool in await mcp.list_tools()}
#         result = await tools["get_order"].ainvoke(input={"order_id": "Scom20261002"})
#         print(result)


async def main():
    async with MCPAdapter(Path("orders_server.py")) as mcp:
        orders_server_mcp_tools = await mcp.list_tools()

        agent = create_agent(
            model=get_chat_model(get_settings()), tools=orders_server_mcp_tools
        )

        query = "Where is my order Scom20261001"
        result = await agent.ainvoke({"messages": [HumanMessage(query)]})

        print(result["messages"][-1].text)


if __name__ == "__main__":
    asyncio.run(main())
