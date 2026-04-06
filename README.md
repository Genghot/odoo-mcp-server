# Odoo MCP Server

[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-pink)](https://github.com/sponsors/Genghot)

Generic MCP server for Claude Code ↔ Odoo integration via JSON-RPC.

```
┌──────────┐     stdio     ┌──────────────┐   JSON-RPC   ┌──────────┐
│  Claude  │──────────────▶│  MCP Server  │─────────────▶│  Odoo    │
│  Code    │◀──────────────│  (Python)    │◀─────────────│  Instance│
└──────────┘               └──────────────┘              └──────────┘
```

Works with any Odoo model, any module, any version (14+). Uses only Odoo's built-in `/jsonrpc` endpoint — no server-side module required.

## Setup

```bash
# Clone and install
cd odoo-mcp-server
python3 -m venv .venv
source .venv/bin/activate
pip install -e .

# Configure
cp .env.example .env
# Edit .env with your Odoo connection details
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ODOO_URL` | `http://localhost:8069` | Odoo instance URL |
| `ODOO_DB` | `odoo19` | Database name |
| `ODOO_USER` | `admin` | Login username |
| `ODOO_PASSWORD` | `admin` | Login password |

## Claude Code Integration

Add to your Claude Code MCP settings (`~/.claude.json` or project `.mcp.json`):

```json
{
  "mcpServers": {
    "odoo": {
      "command": "/path/to/odoo-mcp-server/.venv/bin/python",
      "args": ["-m", "odoo_mcp"],
      "env": {
        "ODOO_URL": "http://localhost:8069",
        "ODOO_DB": "your_database",
        "ODOO_USER": "admin",
        "ODOO_PASSWORD": "admin"
      }
    }
  }
}
```

## Tools

### `odoo_authenticate`

Connect and authenticate to the Odoo instance. Auto-called on first tool use if not called explicitly.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | No | Override ODOO_URL |
| `db` | string | No | Override ODOO_DB |
| `login` | string | No | Override ODOO_USER |
| `password` | string | No | Override ODOO_PASSWORD |

### `odoo_search_read`

Search and read records from any model.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name (e.g. `sale.order`) |
| `domain` | array | No | Domain filter (default: `[]`) |
| `fields` | array | No | Fields to return (default: all) |
| `limit` | integer | No | Max records (default: 80) |
| `offset` | integer | No | Pagination offset |
| `order` | string | No | Sort order (e.g. `create_date desc`) |

### `odoo_read`

Read specific records by IDs.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name |
| `ids` | array | Yes | Record IDs |
| `fields` | array | No | Fields to return |

### `odoo_create`

Create one or more records.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name |
| `values` | object/array | Yes | Values dict or list of dicts |

### `odoo_write`

Update existing records.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name |
| `ids` | array | Yes | Record IDs to update |
| `values` | object | Yes | Field values to write |

### `odoo_unlink`

Delete records.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name |
| `ids` | array | Yes | Record IDs to delete |

### `odoo_execute`

Call any method on any model. Triggers wizards, actions, and custom business logic.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name |
| `method` | string | Yes | Method name |
| `args` | array | No | Positional arguments |
| `kwargs` | object | No | Keyword arguments |
| `ids` | array | No | Record IDs (prepended to args) |

### `odoo_fields_get`

Inspect model schema — fields, types, labels, relations.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name |
| `attributes` | array | No | Attributes to return (default: `string`, `type`, `relation`, `required`, `readonly`) |

### `odoo_search_count`

Count records matching a domain.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model name |
| `domain` | array | No | Domain filter (default: `[]`) |

## Usage Examples

```
"Show me all confirmed sale orders"
→ odoo_search_read("sale.order", [["state","=","sale"]], ["name","partner_id","amount_total"])

"What fields does account.payment have?"
→ odoo_fields_get("account.payment")

"Confirm order SO042"
→ odoo_execute("sale.order", "action_confirm", ids=[42])

"How many active products are there?"
→ odoo_search_count("product.template", [["active","=",true]])
```

## Project Structure

```
odoo-mcp-server/
├── src/
│   └── odoo_mcp/
│       ├── __init__.py
│       ├── __main__.py        # python -m odoo_mcp entry point
│       ├── server.py          # MCP server setup (FastMCP + stdio)
│       ├── odoo_client.py     # JSON-RPC client (auth, execute_kw, reconnect)
│       └── tools.py           # MCP tool definitions
├── pyproject.toml
├── .env.example
└── README.md
```

## Security

- Credentials stored in environment variables or `.env` file (never hardcoded)
- `.env` is in `.gitignore`
- MCP server runs locally via stdio — no network exposure
- All operations run under the authenticated Odoo user's access rights
