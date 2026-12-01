from fastmcp import FastMCP

mcp = FastMCP("math-server")


@mcp.tool  # agent tool
def add(a: int, b: int):
    return a + b


@mcp.tool  # agent tool
def ahmad(a: int, b: int, c: int):
    return a + b + c


if __name__ == "__main__":
    mcp.run()
