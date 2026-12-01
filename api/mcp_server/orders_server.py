import psycopg
from fastmcp import FastMCP

mcp = FastMCP("order-server")
DATABASE_URI = "postgresql://postgres:ahmad.6461@localhost:5432/test"


@mcp.tool
def get_order(order_id: str):
    "Get status of one order by its order number, like Scom202611001"
    with psycopg.connect(DATABASE_URI) as conn:
        row = conn.execute(
            query="SELECT * FROM orders WHERE id = %s", params=(order_id,)
        ).fetchone()
    if row is None:
        return {"error": "order not found"}
    return {"order_id": row[0], "order_status": row[1]}


@mcp.tool
def cancel_path():
    pass


if __name__ == "__main__":
    mcp.run()
