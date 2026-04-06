## Context

This is a greenfield Python project that creates an MCP server bridging Claude Code to Odoo via JSON-RPC. Odoo exposes a standard `/jsonrpc` endpoint for all RPC operations (authentication, `execute_kw`). The MCP SDK from Anthropic provides a Python framework for building stdio-based MCP servers. No Odoo-side modifications are needed.

The target audience is developers using Claude Code who want to interact with a running Odoo instance for development verification, data inspection, and automated testing.

## Goals / Non-Goals

**Goals:**
- Provide a working MCP server that Claude Code can use to perform CRUD and method execution on any Odoo model
- Handle authentication, session management, and auto-reconnect transparently
- Keep the codebase minimal and easy to understand (3-4 source files)
- Support Odoo 14+ via standard JSON-RPC (no version-specific code)

**Non-Goals:**
- No HTTP/SSE transport (stdio only)
- No multi-instance connection management
- No caching layer
- No custom Odoo module or endpoint
- No UI components

## Decisions

### 1. Use `aiohttp` for HTTP client over `requests`

**Choice:** `aiohttp` for async JSON-RPC calls.
**Rationale:** The MCP SDK is async-native (built on `anyio`). Using `aiohttp` avoids blocking the event loop. `requests` would require wrapping in `run_in_executor`, adding complexity.
**Alternative considered:** `requests` with thread executor — simpler API but unnecessary threading overhead in an async context.

### 2. Single-module tool registration over separate tool classes

**Choice:** All nine tools defined in a single `tools.py` module using the MCP SDK's `@server.tool()` decorator pattern.
**Rationale:** The tools are thin wrappers around the Odoo client. Separate classes would add abstraction without benefit. A single file keeps the mapping between MCP tool names and Odoo RPC calls visible at a glance.
**Alternative considered:** One file per tool — rejected as over-engineering for simple pass-through functions.

### 3. Lazy authentication with auto-reconnect

**Choice:** Auto-authenticate on first tool call if no session exists. Re-authenticate transparently on session expiry (Odoo returns specific error codes).
**Rationale:** Reduces friction — developers don't need to explicitly call `odoo_authenticate` first. The explicit tool remains available for overriding credentials.
**Alternative considered:** Require explicit auth before any operation — rejected as it adds an unnecessary step for the common case.

### 4. Environment-based configuration with `.env` support

**Choice:** Read `ODOO_URL`, `ODOO_DB`, `ODOO_USER`, `ODOO_PASSWORD` from environment variables, with `python-dotenv` as optional fallback.
**Rationale:** Aligns with MCP server convention (env vars passed in Claude Code config). `.env` support helps local development.
**Alternative considered:** YAML/TOML config file — rejected as it adds a config format dependency and diverges from MCP conventions.

### 5. Project structure: `src/odoo_mcp/` package layout

**Choice:** Standard `src/` layout with `pyproject.toml`.
**Rationale:** Modern Python packaging best practice. Allows `python -m odoo_mcp.server` invocation as specified in MCP config. Easy to install via `pip install -e .` for development.

## Risks / Trade-offs

- **[Session management complexity]** → Odoo sessions can expire unpredictably. Mitigation: Catch authentication errors and retry once with fresh credentials before surfacing the error.
- **[Large result sets]** → `search_read` with no limit could return thousands of records. Mitigation: Default limit of 80 records; Claude can paginate with offset.
- **[Credential exposure]** → Env vars could leak in logs. Mitigation: Never log credentials; `.env` in `.gitignore`; document security practices.
- **[Odoo version differences]** → Some methods may not exist in older versions. Mitigation: Use only `execute_kw` which is stable across Odoo 14+. Version-specific behavior is the caller's responsibility.
