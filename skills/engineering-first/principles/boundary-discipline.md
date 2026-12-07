# Boundary Discipline

Validate and parse untrusted inputs where they enter a trust boundary, and represent checked data in the domain model where the language permits. Inside, rely on invariants only when every caller establishes them. An internal public API, persistence read, concurrency transition or security-sensitive operation may still need validation. Trace callers before removing guards. Keep framework and transport concerns out of domain logic when the project’s architecture benefits; extract pure functions where they clarify rather than adding layers.

**Related:** Type System Discipline; Model the Domain.
