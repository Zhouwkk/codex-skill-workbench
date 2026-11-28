# Migration plan (not authorization)
Target root, snapshot, scope, project role, current task/owner, target tree, protected boundaries, external resources, upstream obligations, current recovery method and verification evidence.

| Source | Target / keep / exception / blocked / unknown | Role & lifecycle | Evidence & consumers | Impact / repairs | Baseline / check / rollback |
| --- | --- | --- | --- | --- | --- |

For affected experiments, include the original command/cwd and the before→after correspondence for the effective checkpoint and dataset revision/split. Identify the selector or evidence used and any unresolved historical bindings.

List all affected files or proven homogeneous groups; expand file-level plan for deterministic checker. Explicitly list unscanned scope and unknowns. Include authorized implementation batches, space/backup coverage, before checks, after checks, allowed execution budget, approval and stop criteria. No overwrites or implicit deletes. Keep actual data, source, and historical results recoverable. The JSON validator plan is a separate machine-readable view if needed, not a second manually maintained source of facts.
