# Change structure while holding behavior

Identify and pin the observable contract using existing tests or an appropriate characterization check. Trace callers. Remove only justified complexity, move in small steps, and compare before and after on the relevant surface. Report contract, equivalence evidence and remaining gaps.


A refactor preserves observable behavior; report a discovered new requirement or bug separately. Pin the contract with a characterization test, snapshot, recorded replay or comparable evidence before moving it. Compare the target structure against actual ownership and access paths. Check renamed references in strings, configuration and documentation as well as code. Confirm that the result actually removes reader load or invalid states without breaking the pinned contract.
