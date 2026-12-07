# Migrate Callers Then Delete Legacy APIs

For an internal API whose callers and deployment are controlled, inventory and migrate every caller, update behavioral tests and remove the obsolete path when all consumers have moved. First check external consumers, supported versions, persisted data and rolling deployment. When coordinated migration is unsafe, define a temporary compatibility boundary and removal condition rather than breaking the contract. Never delete a public or legacy API solely because a replacement exists.

**Related:** Respect Contracts and Scope; Outcome-Oriented Execution.
