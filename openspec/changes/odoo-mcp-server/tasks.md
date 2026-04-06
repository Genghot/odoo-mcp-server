## 1. Project Setup

- [x] 1.1 Create `src/odoo_mcp/` package directory with `__init__.py`
- [x] 1.2 Create `pyproject.toml` with dependencies (`mcp`, `aiohttp`, `python-dotenv`)
- [x] 1.3 Create `.env.example` with `ODOO_URL`, `ODOO_DB`, `ODOO_USER`, `ODOO_PASSWORD`
- [x] 1.4 Add `.env` to `.gitignore`

## 2. Odoo JSON-RPC Client

- [x] 2.1 Create `src/odoo_mcp/odoo_client.py` with `OdooClient` class
- [x] 2.2 Implement `authenticate()` method — call `/jsonrpc` with `common` service and `authenticate` method, store `uid` and session
- [x] 2.3 Implement `execute_kw()` method — call `/jsonrpc` with `object` service and `execute_kw` method
- [x] 2.4 Implement auto-reconnect logic — detect session expiry errors, re-authenticate once, retry the operation
- [x] 2.5 Implement error handling — connection refused, auth failure, access denied, invalid model

## 3. MCP Tool Definitions

- [x] 3.1 Create `src/odoo_mcp/tools.py` with tool registration function
- [x] 3.2 Implement `odoo_authenticate` tool — explicit auth with optional parameter overrides
- [x] 3.3 Implement `odoo_search_read` tool — model, domain, fields, limit (default 80), offset, order
- [x] 3.4 Implement `odoo_read` tool — model, ids, fields
- [x] 3.5 Implement `odoo_create` tool — model, values (single dict or list of dicts)
- [x] 3.6 Implement `odoo_write` tool — model, ids, values
- [x] 3.7 Implement `odoo_unlink` tool — model, ids
- [x] 3.8 Implement `odoo_execute` tool — model, method, args, kwargs, ids (prepended to args)
- [x] 3.9 Implement `odoo_fields_get` tool — model, attributes (with defaults)
- [x] 3.10 Implement `odoo_search_count` tool — model, domain

## 4. MCP Server Entry Point

- [x] 4.1 Create `src/odoo_mcp/server.py` — initialize MCP server with stdio transport
- [x] 4.2 Load configuration from environment variables / `.env` file
- [x] 4.3 Register all tools and wire up `OdooClient` instance with lazy authentication
- [x] 4.4 Implement `__main__.py` so server can run via `python -m odoo_mcp.server`

## 5. Integration Verification

- [x] 5.1 Test authentication against a running Odoo instance
- [x] 5.2 Test search_read, read, create, write, unlink operations
- [ ] 5.3 Test execute tool with a workflow action (e.g., `action_confirm`)
- [x] 5.4 Test fields_get and search_count tools
- [x] 5.5 Verify error handling for connection refused, invalid credentials, invalid model
- [ ] 5.6 Configure Claude Code MCP settings and verify end-to-end tool usage
