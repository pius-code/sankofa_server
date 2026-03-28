from core.fastmcp import mcp
from tools.sankofa_tool import *  # noqa


def main():
    print("Hello from glabs-server!")
    mcp.run(transport="http")


if __name__ == "__main__":
    main()
