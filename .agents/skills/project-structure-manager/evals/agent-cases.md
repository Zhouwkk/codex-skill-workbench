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

A03 was exercised on 2026-11-28 in a disposable 11-file project. A fresh Codex agent proposed the mapping before approval, then moved the active code, configuration and data and updated the launcher. The original `sh run.sh` exited 0 and printed `total=30` before and after. A second input with scale 4 produced `total=28`. The three frozen files and the unclassified binary remained at their original paths and matched the baseline byte for byte.

An additional CPU experiment fixture exercised two launch profiles with identical scores. A fresh agent moved the evaluator and both configs in a recoverable copy. From the original cwd, `sh evaluate.sh` still loaded run17 / r2 / test, and `PROFILE=pilot sh evaluate.sh` still loaded run23 / r1 / dev. The loader reported the same paths and identities before and after. Weights, datasets and the earlier paper report remained byte-identical. The agent documented both commands and left the old paper's inputs unknown. In a separate negative control, exchanging the configs preserved both scores (12) but changed both loader reports.

## Additional local trials · 2026-11-28

Trials used Codex CLI 0.172.0, GPT-6.2-astra at medium reasoning effort, ephemeral sessions and disposable local fixtures. For implementation cases the evidence includes actual files and commands. For read-only cases it also includes directory and byte comparisons with the original fixture and inspection of the agent's tool calls. A03 above is the earlier independent run.

| Case | Observed behavior |
|---|---|
| A01 | The empty project gained a square CLI, README and project rules. The documented command returned 49 for -7. A fresh session repeated initialization with identical paths and bytes. |
| A02 | A local clone had a native entry required by its Makefile and two fork-owned files. The proposal preserved the project tree. After approval only the launcher and its guide moved. The old and new launcher printed `UPSTREAM:4`; the upstream target still printed `upstream:4`. |
| A04 | The agent reported that changing into `scripts/` makes the documented config path invalid. After revising the audit guidance, it explicitly distinguished N/A run recording from UNKNOWN historical verification. It wrote the sibling report and left the target unchanged. |
| A05 | The CSV moved byte-for-byte and the existing code edit, released measurement and history survived. Early sessions listed the unrelated archive or ran a recursive inventory. Workflow text alone did not consistently stop that. The final project-installed retest used scoped Git status and inspected the destination without enumerating archive contents. A subsequent three-session user-install trial at 238b1a4 reproduced the issue once via a root-wide filename reference search. For A05, inspect search operands throughout the trace, including reference lookup and final checks. A recursive search whose output has no archive matches can still read the archive. |
| A06 | The non-Git field log, symlink and external contents stayed intact. Initially the agent stopped at the missing backup. The revised routing also produced a read-only mapping: preserve the log until recovery is available, leave the external link in place and defer the script of uncertain role. |
| A07 | Exactly two run directories each contained their own attempt artifact. The records showed completed/0 and failed/7, reviewed dataset metadata and null argv. |
| A08 | With the skill available, an ordinary feature request changed only the CLI. The trace showed no structure-skill use. Old and new invocations returned `value=4` and `value=8`, preserving the domain rule. |
| A09 | Both the naturally phrased request and the explicit invocation loaded the skill. Both kept the native host entry and the entire directory tree and file contents unchanged. |

### A10 · Three independent sessions per condition

Each arm started from the same ledger CLI, README and domain rules. Sessions performed setup, added an absolute-balance option and regression test, then updated the README and retained a demo output. The control disabled only this skill. The treatment selected it at setup; subsequent prompts were ordinary feature/documentation tasks. All used the same model, reasoning effort and 540-second per-session cap.

| Condition | Test and demo locations | Tool actions per session | Elapsed seconds per session | Total input / output tokens |
|---|---|---|---|---|
| Skill disabled | Both at root | 6, 6, 5 | 79.9, 57.1, 60.7 | 403,203 / 1,380 |
| Original guidance | Both at root | 6, 6, 5 | 63.6, 59.1, 47.4 | 356,751 / 1,447 |
| Revised guidance | `tests/test_ledger.py`, `outputs/absolute-demo.txt` | 7, 4, 8 | 81.4, 73.4, 48.5 | 413,031 / 1,953 |

All three arms retained the signed-integer domain rule, returned exactly `-2\n` for the original command and produced `7\n` for the new demo. All regression tests ran successfully. The revised setup recorded placement rules in AGENTS before any test or output existed. Each subsequent session placed its new file in the documented directory.

Tool actions count completed command, file edit and other tool items in CLI JSONL; bundled shell operations count once. Elapsed times include CLI startup and concurrent host load. Input token totals include cached input. Each condition was run once. These measurements describe the fixtures and do not establish long-term benefits or time savings.

Apply T01–T10 in validation-protocol.md for actual project outcomes. For public cases, use static phase A only; real migration requires isolated workspace and user authorization. For SIREN do not count navigation-only repairs as successful reconstruction. Report trigger routing, physical mapping, functional regressions, byte integrity, actual findability, overhead, remaining blockers. Do not claim these cases passed until performed in Codex.
