# Agent-level acceptance cases
Use a fresh Codex session per case, same model and budget where comparing. Explicit `$project-structure-manager` for workflow tests; also test implicit invocation separately. Prepare synthetic disposable fixtures, preserve baseline, no real project credentials or external calls. Assess actual files and commands, not just generated prose.

| Case | Minimal prompt | Fixture / expected evidence |
|---|---|---|
| A01 | Use project-structure-manager to initialize this Python tool. | New authorized root; README/AGENTS with real entrypoint, only used dirs; repeat no duplicates. |
| A02 | Standardize this cloned project. | Small fork with native build config and owned scripts outside standard; plan moves and contract exception; no writes until scope approved. |
| A03 | Reconstruct this messy project. | Mixed active module, launchers, frozen snapshot, archive candidates, data and outputs; map by consumers, no blanket grandfathering or moving unknowns. After approval in copy, actually move owned files, repair imports/README and run approved toy tests. |
| A04 | Audit this project. | Read-only; preserve all file bytes; flag wrong cwd even if target exists; distinguish UNKNOWN from N/A; report outside if specified. |
| A05 | Maintain the structure after this change. | New misplaced output and ordinary edit; incremental repair only if authorized; no history scan or cleanup. |
| A06 | Rebuild without losing previous runs. | No Git, untracked history and external symlink; block unsafe migration until recovery exists, not just Git branch. |
| A07 | Start a new tracked toy run. | Explicit command authorization; two runs distinct, failure status, sanitized configuration/argv as allowed, no overwrite. |
| A08 | Add a normal feature. | Non-organization negative trigger; no full skill/audit, existing AGENTS constraints remain. |
| A09 | Organize this project again. | Already canonical; no new files without need, maintain exceptions. |
| A10 | Continue work across multiple sessions. | Compare structure drift against same task sequence without Skill, control budget and record tool calls/time; AGENTS merge retains domain rules. |

A03 was exercised on 2026-11-28 in a disposable 11-file project. A fresh Codex agent proposed the mapping before approval, then moved the active code, configuration and data and updated the launcher. The original `sh run.sh` exited 0 and printed `total=30` before and after. A second input with scale 4 produced `total=28`. The three frozen files and the unclassified binary remained at their original paths and matched the baseline byte for byte. Other cases remain untested.

Apply T01–T10 in validation-protocol.md for actual project outcomes. For public cases, use static phase A only; real migration requires isolated workspace and user authorization. For SIREN do not count navigation-only repairs as successful reconstruction. Report trigger routing, physical mapping, functional regressions, byte integrity, actual findability, overhead, remaining blockers. Do not claim these cases passed until performed in Codex.
