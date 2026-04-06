## ADDED Requirements

### Requirement: Execute arbitrary methods on any model
The `odoo_execute` tool SHALL call `execute_kw` with any specified method name on any model, passing positional args and keyword args.

#### Scenario: Execute a workflow action on records
- **WHEN** `odoo_execute` is called with model `sale.order`, method `action_confirm`, and ids `[42]`
- **THEN** the system calls `execute_kw("sale.order", "action_confirm", [[42]])` and returns the method's return value

#### Scenario: Execute with positional and keyword arguments
- **WHEN** `odoo_execute` is called with model `product.template`, method `fields_get`, args `[]`, and kwargs `{"attributes": ["string","type"]}`
- **THEN** the system passes both args and kwargs to `execute_kw` and returns the result

#### Scenario: IDs prepended to args
- **WHEN** `odoo_execute` is called with ids `[1, 2]` and args `["arg1"]`
- **THEN** the system prepends the IDs list to args, calling `execute_kw(model, method, [[1, 2], "arg1"], kwargs)`

#### Scenario: Method raises an error
- **WHEN** the called method raises an Odoo exception (e.g., UserError, ValidationError)
- **THEN** the system returns the error message from Odoo
