# Reach the target without losing required contracts

Inventory consumers, data, public APIs and deployment constraints. Establish target state and whether mixed versions must coexist. Sequence changes and any required compatibility, migrate callers and remove old paths only when safe. Verify each boundary and final behavior.


Inventory externally visible contracts, persisted data, configuration, callers and concurrently deployed versions. Establish forward and rollback or recovery paths, and define phase boundaries where mixed versions must work. Pin the old behavior where relevant; verify each unit and migrate all controlled callers. Delete compatibility paths only after evidence they are no longer needed and authorization covers their removal.
