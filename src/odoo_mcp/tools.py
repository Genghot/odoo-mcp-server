"""MCP tool definitions for Odoo operations."""

import json

from mcp.server.fastmcp import FastMCP

from .odoo_client import OdooClient, OdooError


def register_tools(mcp: FastMCP, client: OdooClient) -> None:
    """Register all Odoo tools on the MCP server."""

    @mcp.tool()
    async def odoo_authenticate(
        url: str | None = None,
        db: str | None = None,
        login: str | None = None,
        password: str | None = None,
    ) -> str:
        """Connect and authenticate to the Odoo instance.

        Must be called first, or is auto-called on first tool use.
        Parameters override environment variable defaults.

        Args:
            url: Odoo URL (overrides ODOO_URL env var)
            db: Database name (overrides ODOO_DB env var)
            login: Username (overrides ODOO_USER env var)
            password: Password (overrides ODOO_PASSWORD env var)
        """
        try:
            result = await client.authenticate(url, db, login, password)
            return json.dumps(result)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_search_read(
        model: str,
        domain: list | None = None,
        fields: list[str] | None = None,
        limit: int = 80,
        offset: int = 0,
        order: str | None = None,
    ) -> str:
        """Search and read records from any Odoo model.

        Args:
            model: Odoo model name (e.g. 'sale.order', 'res.partner')
            domain: Odoo domain filter (e.g. [["state","=","sale"]]). Default: []
            fields: Fields to return (e.g. ["name","email"]). Default: all fields
            limit: Max records to return. Default: 80
            offset: Pagination offset. Default: 0
            order: Sort order (e.g. 'create_date desc')
        """
        try:
            kwargs = {"limit": limit, "offset": offset}
            if fields:
                kwargs["fields"] = fields
            if order:
                kwargs["order"] = order
            result = await client.execute_kw(
                model, "search_read", [domain or []], kwargs
            )
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_read(
        model: str,
        ids: list[int],
        fields: list[str] | None = None,
    ) -> str:
        """Read specific records by IDs.

        Args:
            model: Odoo model name (e.g. 'res.partner')
            ids: List of record IDs to read
            fields: Fields to return. Default: all fields
        """
        try:
            kwargs = {}
            if fields:
                kwargs["fields"] = fields
            result = await client.execute_kw(model, "read", [ids], kwargs)
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_create(
        model: str,
        values: dict | list[dict],
    ) -> str:
        """Create one or more records.

        Args:
            model: Odoo model name (e.g. 'res.partner')
            values: Field values dict, or list of dicts for multi-create
        """
        try:
            result = await client.execute_kw(model, "create", [values])
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_write(
        model: str,
        ids: list[int],
        values: dict,
    ) -> str:
        """Update existing records.

        Args:
            model: Odoo model name (e.g. 'res.partner')
            ids: Record IDs to update
            values: Field values to write
        """
        try:
            result = await client.execute_kw(model, "write", [ids, values])
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_unlink(
        model: str,
        ids: list[int],
    ) -> str:
        """Delete records.

        Args:
            model: Odoo model name (e.g. 'res.partner')
            ids: Record IDs to delete
        """
        try:
            result = await client.execute_kw(model, "unlink", [ids])
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_execute(
        model: str,
        method: str,
        args: list | None = None,
        kwargs: dict | None = None,
        ids: list[int] | None = None,
    ) -> str:
        """Call any method on any Odoo model.

        This is the most powerful tool — it can trigger wizards, run actions,
        and call custom business logic.

        Args:
            model: Odoo model name (e.g. 'sale.order')
            method: Method name to call (e.g. 'action_confirm')
            args: Positional arguments. Default: []
            kwargs: Keyword arguments. Default: {}
            ids: Record IDs — prepended to args if provided
        """
        try:
            call_args = list(args) if args else []
            if ids is not None:
                call_args.insert(0, ids)
            result = await client.execute_kw(
                model, method, call_args, kwargs
            )
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_fields_get(
        model: str,
        attributes: list[str] | None = None,
    ) -> str:
        """Inspect model schema — fields, types, labels, relations.

        Args:
            model: Odoo model name (e.g. 'sale.order')
            attributes: Field attributes to return. Default: ["string","type","relation","required","readonly"]
        """
        try:
            if attributes is None:
                attributes = ["string", "type", "relation", "required", "readonly"]
            result = await client.execute_kw(
                model, "fields_get", [], {"attributes": attributes}
            )
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})

    @mcp.tool()
    async def odoo_search_count(
        model: str,
        domain: list | None = None,
    ) -> str:
        """Count records matching a domain without fetching data.

        Args:
            model: Odoo model name (e.g. 'sale.order')
            domain: Odoo domain filter. Default: []
        """
        try:
            result = await client.execute_kw(
                model, "search_count", [domain or []]
            )
            return json.dumps(result, default=str)
        except OdooError as e:
            return json.dumps({"error": str(e)})
