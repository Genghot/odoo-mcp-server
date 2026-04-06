## ADDED Requirements

### Requirement: Inspect model field schema
The `odoo_fields_get` tool SHALL call `execute_kw` with method `fields_get` on the specified model, returning field metadata.

#### Scenario: Get all field attributes with defaults
- **WHEN** `odoo_fields_get` is called with model `sale.order` and no attributes parameter
- **THEN** the system returns a dict of field names mapped to their attributes including `string`, `type`, `relation`, `required`, and `readonly`

#### Scenario: Get specific field attributes
- **WHEN** `odoo_fields_get` is called with model `res.partner` and attributes `["string", "type"]`
- **THEN** the system returns only the requested attributes for each field

### Requirement: Count records matching a domain
The `odoo_search_count` tool SHALL call `execute_kw` with method `search_count` on the specified model and domain.

#### Scenario: Count with domain filter
- **WHEN** `odoo_search_count` is called with model `sale.order` and domain `[["state","=","sale"]]`
- **THEN** the system returns an integer count of matching records

#### Scenario: Count with empty domain
- **WHEN** `odoo_search_count` is called with model `res.partner` and no domain
- **THEN** the system returns the total count of all accessible records in the model
