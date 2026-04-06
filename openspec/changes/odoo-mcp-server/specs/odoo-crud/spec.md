## ADDED Requirements

### Requirement: Search and read records from any model
The `odoo_search_read` tool SHALL call `execute_kw` with method `search_read` on the specified model, applying domain filters, field selection, limit, offset, and order.

#### Scenario: Basic search with domain filter
- **WHEN** `odoo_search_read` is called with model `sale.order` and domain `[["state","=","sale"]]`
- **THEN** the system returns a list of record dicts matching the domain

#### Scenario: Search with field selection and limit
- **WHEN** `odoo_search_read` is called with model `res.partner`, fields `["name","email"]`, and limit `10`
- **THEN** the system returns at most 10 records with only the `name` and `email` fields

#### Scenario: Default limit applied
- **WHEN** `odoo_search_read` is called without a limit parameter
- **THEN** the system applies a default limit of 80 records

#### Scenario: Invalid model name
- **WHEN** `odoo_search_read` is called with a non-existent model name
- **THEN** the system returns an error: "Model '{model}' not found"

### Requirement: Read specific records by ID
The `odoo_read` tool SHALL call `execute_kw` with method `read` on the specified model and record IDs.

#### Scenario: Read existing records
- **WHEN** `odoo_read` is called with model `res.partner` and ids `[1, 2, 3]`
- **THEN** the system returns a list of record dicts for the specified IDs

#### Scenario: Read with field selection
- **WHEN** `odoo_read` is called with model `res.partner`, ids `[1]`, and fields `["name"]`
- **THEN** the system returns only the requested fields for the specified record

### Requirement: Create records
The `odoo_create` tool SHALL call `execute_kw` with method `create` on the specified model with the provided values.

#### Scenario: Create a single record
- **WHEN** `odoo_create` is called with model `res.partner` and values `{"name": "Test Partner"}`
- **THEN** the system creates the record and returns the new record ID

#### Scenario: Create multiple records
- **WHEN** `odoo_create` is called with model `res.partner` and values as a list of dicts
- **THEN** the system creates all records and returns a list of new record IDs

### Requirement: Update records
The `odoo_write` tool SHALL call `execute_kw` with method `write` on the specified model, IDs, and values.

#### Scenario: Update existing records
- **WHEN** `odoo_write` is called with model `res.partner`, ids `[1]`, and values `{"name": "Updated"}`
- **THEN** the system updates the records and returns `true`

### Requirement: Delete records
The `odoo_unlink` tool SHALL call `execute_kw` with method `unlink` on the specified model and IDs.

#### Scenario: Delete existing records
- **WHEN** `odoo_unlink` is called with model `res.partner` and ids `[999]`
- **THEN** the system deletes the records and returns `true`

#### Scenario: Access denied on delete
- **WHEN** `odoo_unlink` is called and the authenticated user lacks delete permission
- **THEN** the system returns the Odoo AccessError message
