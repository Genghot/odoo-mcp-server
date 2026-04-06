## Why

We need a way for Claude Code to interact with live Odoo instances — querying data, inspecting models, creating records, and executing business logic — without requiring developers to switch to a browser or write throwaway scripts. An MCP server bridging Claude Code to Odoo via JSON-RPC enables dev acceleration, automated testing, and live data verification using only Odoo's built-in RPC endpoints.

## What Changes

- New standalone Python MCP server using Anthropic's `mcp` SDK with stdio transport
- JSON-RPC client wrapper for Odoo authentication and `execute_kw` calls
- Nine MCP tools: `odoo_authenticate`, `odoo_search_read`, `odoo_read`, `odoo_create`, `odoo_write`, `odoo_unlink`, `odoo_execute`, `odoo_fields_get`, `odoo_search_count`
- Configuration via environment variables / `.env` file (URL, database, user, password)
- Auto-reconnect on session expiry
- Packaged as a Python project with `pyproject.toml` for easy installation

## Capabilities

### New Capabilities
- `odoo-connection`: Authentication and session management for Odoo JSON-RPC communication, including auto-reconnect on session expiry
- `odoo-crud`: Generic CRUD operations (search_read, read, create, write, unlink) on any Odoo model via JSON-RPC
- `odoo-execute`: Arbitrary method execution on any Odoo model, enabling workflow triggers, wizard calls, and custom business logic
- `odoo-introspection`: Model schema inspection via fields_get and record counting via search_count

### Modified Capabilities

_None — this is a new project._

## Impact

- **New code:** Python package under `src/odoo_mcp/` with server, client, and tools modules
- **Dependencies:** `mcp` (Anthropic Python SDK), `requests` or `aiohttp`, `python-dotenv`
- **Configuration:** Claude Code MCP settings need an `odoo` server entry pointing to this package
- **Odoo side:** Zero changes required — uses only built-in `/jsonrpc` endpoint
- **Security:** Credentials in env vars, `.env` in `.gitignore`, stdio-only (no network exposure)
