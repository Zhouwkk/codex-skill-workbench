# Requirement traceability (development)
The normative text from RC.4 §§1–17 is preserved in the split references; the two original protocols are preserved in evals for deep review. The checks below are partial automation; semantic outcomes still require agent-level evaluation.

| Requirement | Runtime implementation | Verification |
|---|---|---|
| P01 navigation | core §6; README template; all write workflows | local link test; A01,A04; T01–T09 |
| P02 roles | core §§3,5; reconstruct deep classification | A03,A04; semantic consumer review |
| P03 canonical placement | core §§4,5; standardize/reconstruct; project policy | policy tests; A02,A03,A05 |
| P04 authority | core §3; documentation; governance | A03,A05; scope/time review |
| P05 task entry | code-organization; README; reconstruct | A01,A03,A04; T05; actual approved test |
| P06 run evidence | run-management; run-tool; record_run.py | wrapper test; A07; T06–T08 |
| P07 lifecycle | core §5.2; data, run and docs; migration | A03,A06; consumer/retention review |
| P08 protection | SKILL boundaries; migration; read-only validators | symlink, traversal, collision, hashes, no target writes; A06 |
| P09 consistency | core §6; documentation; check_references.py | links tests; A04 semantic cwd; T05 |
| P10 risk verification | verification; all write workflows | hash tests and planned functional baselines; A03 |
| P11 contracts | core §5.0; code-organization; standardize | policy exception test; A02 |
| P12 useful files | SKILL; initialize, maintain, reconstruct | A01,A09 idempotency; semantic review |

Seven demand dimensions / 28 requirements and nine information types are retained in core-standard §§2–3. The eight design principles and four-layer governance remain in core-standard and governance. T01–T10 and long-term comparison protocol are preserved in validation-protocol. Templates and workflows operationalize these; no claim that a deterministic script can verify all semantic requirements. Actual human time, Codex token cost, cross-project effectiveness and sustained governance require real application.
