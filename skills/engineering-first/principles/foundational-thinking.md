# Foundational Thinking

Before nontrivial logic, identify the data shape, ownership and access patterns. Choose structures that make expected changes and invalid states easier to reason about. For concurrent actors, identify shared writes and isolate them when possible. Prepare a shared scaffold or verification baseline first only when it enables later work; a focused change need not introduce one. Keep the chosen structure proportional to the risk and current requirements.

**Related:** Model the Domain; Separate Before Serializing Shared State.
