import asyncio

from app.core.config import get_settings
from app.llm.models import get_chat_model
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage

SERVER = {
    "mcpServers": {
        "postgres": {
            "command": "uvx",
            "args": ["--overrides", "fix.txt", "postgres-mcp@0.3.0"],
            "env": {
                "DATABASE_URI": "postgresql://postgres:ahmad.6461@localhost:5432/test"
            },
        }
    }
}

# postgreSQL MCP Server (postgreSQL MCP pro) ---- MCP Tools?


# async def main():
#     async with MCPAdapter(SERVER) as mcp:
#         tools = await mcp.list_tools()
#         for tool in tools:
#             print(tool.name)


async def main():
    async with MCPAdapter(SERVER) as mcp:
        postgreSQL_mcp_tools = await mcp.list_tools()

        agent = create_agent(
            model=get_chat_model(get_settings()),
            tools=postgreSQL_mcp_tools,
            system_prompt="",
        )

        query = "Where is my order Scom20261009"
        results = await agent.ainvoke({"messages": [HumanMessage(query)]})
        print(results["messages"][-1].text)


if __name__ == "__main__":
    asyncio.run(main())


# list_schemas
# list_objects
# get_object_details
# explain_query
# analyze_workload_indexes
# analyze_query_indexes
# analyze_db_health
# get_top_queries
# execute_sql
