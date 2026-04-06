## ADDED Requirements

### Requirement: Authenticate with Odoo via JSON-RPC
The system SHALL authenticate with an Odoo instance by calling the `/jsonrpc` endpoint with `common` service and `authenticate` method. It SHALL store the returned `uid` and session cookie for subsequent requests.

#### Scenario: Successful authentication with env vars
- **WHEN** the `odoo_authenticate` tool is called with no parameters and `ODOO_URL`, `ODOO_DB`, `ODOO_USER`, `ODOO_PASSWORD` environment variables are set
- **THEN** the system authenticates using those values and returns session info containing `uid`, user name, and database name

#### Scenario: Successful authentication with parameter overrides
- **WHEN** the `odoo_authenticate` tool is called with explicit `url`, `db`, `login`, and `password` parameters
- **THEN** the system uses the provided parameters instead of environment variables

#### Scenario: Authentication failure
- **WHEN** authentication is attempted with invalid credentials
- **THEN** the system returns an error message: "Authentication failed for {user}@{db}"

#### Scenario: Connection refused
- **WHEN** the Odoo instance is not reachable at the configured URL
- **THEN** the system returns an error message: "Connection refused at {url}"

### Requirement: Auto-authenticate on first tool use
The system SHALL automatically authenticate when any tool is called and no active session exists, using environment variable configuration.

#### Scenario: Implicit authentication
- **WHEN** `odoo_search_read` is called and no prior authentication has occurred
- **THEN** the system first authenticates using environment variables, then executes the search_read operation

### Requirement: Auto-reconnect on session expiry
The system SHALL detect session expiry from Odoo error responses and automatically re-authenticate once before returning an error.

#### Scenario: Session expired during operation
- **WHEN** a tool call fails because the Odoo session has expired
- **THEN** the system re-authenticates and retries the operation once

#### Scenario: Re-authentication also fails
- **WHEN** a tool call fails due to session expiry and re-authentication also fails
- **THEN** the system returns the authentication error to the caller
