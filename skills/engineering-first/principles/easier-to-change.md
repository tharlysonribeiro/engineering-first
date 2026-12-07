# Easier to Change

Prefer a design that keeps plausible changes near their owner and makes contracts visible. Compare existing boundaries and dependencies before introducing an abstraction. For example, one real shared validation rule may belong at one boundary, while two superficially similar workflows should stay separate if sharing couples unrelated change. Avoid speculative extension points and preserve current behavior.

**Related:** Laziness Protocol; Model the Domain.
