"""MCP server entry point for Odoo integration."""

import os

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

from .odoo_client import OdooClient
from .tools import register_tools

load_dotenv()

mcp = FastMCP("odoo")

client = OdooClient(
    url=os.getenv("ODOO_URL", "http://localhost:8069"),
    db=os.getenv("ODOO_DB", "odoo19"),
    login=os.getenv("ODOO_USER", "admin"),
    password=os.getenv("ODOO_PASSWORD", "admin"),
)

register_tools(mcp, client)


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
