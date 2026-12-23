---
name: keel
description: "承重架构设计、评审与治理：模块职责边界、接口契约、状态与依赖归属、保护门禁、腐化审计、迁移与退役（Design, review, or govern load-bearing architecture: boundaries, contracts, state/dependency, guards, drift/rot, migration, retirement）. 边界：固定架构内实现与调试→coding-protocol。"
---

# Keel

Keel discovers, judges, and governs load-bearing arrangements so declared architecture stays enforceable, economical, migratable, and deletable. Use *keel* at module, boundary, and system scale for responsibility, authority/ownership, interfaces/contracts, dependency direction, state/recovery ownership, and change-isolating seams.

## State And Ownership

Select exactly one state from minimal governing evidence; transition only when evidence changes the job:

- **Decision** — establish, change, or compare a load-bearing arrangement (greenfield or authorized change).
- **Judgment** — evaluate adequacy, conformance, or feasibility of a fixed target (design, RFC, change set, or system). If infeasible, finish Open with evidence and required decision authority.
- **Governance** — restore, retain, migrate, retire, or remove an evidenced arrangement/guard, or audit long-lived health when drift or recurring bypass exists.
- **Exit** — a feasible material architecture is already fixed and remaining work only implements, diagnoses, tunes, or tests within it; route to the owning workflow and stop using Keel.

For workspace repo bootstrap (`Decision`) and brownfield entropy reduction (`Judgment` / `Governance`), align invariants with `../governance/references/project-best-practice-matrix.md` (`P1–P7`: Code-as-SSOT, Canonical Implementation, Deep Modules & Deletion Test, `<= 800L` & Tarjan `AST_CYCLES = 0`, Locality of Change, Deletion over Accumulation, Enforceable Architecture) and baseline via `../governance/scripts/project_align.py`.

## Solve Constructively

1. **Frame & inspect** — state question, desired outcome, authority, hard constraints, and criteria; search only decision-changing evidence.
2. **Form, test, or compare** — compare the smallest viable set (including simpler/no-change options); use bounded models or reversible experiments when cheapest.
3. **Integrate & return** — finish **Closed** (result, authority, accountability, risks resolved) or **Open** (strongest recommendation/experiment, decision-changing unknown, owner, next trigger). Stop once detail cannot change the decision.

## Core Principles (1–8)

Full specifications live in `references/principles-detail.md`:

1. **Keep the spine small** — map only applicable load-bearing points; every new concept names what it resolves and retires.
2. **Grade every surface** — assign narrowest compatibility promise (`references/surface-cutover.md`); public/persisted surfaces require version, migration, or clean-break cutover.
3. **Declare authority, writers & projections** — separate fact authority, decision authority, owner, writers, and derived projections (`references/task-routes-and-lenses.md`).
4. **Own boundaries & scope** — name explicit ownership and non-ownership; cross boundaries only via public surfaces or assembly seams.
5. **Design negative path & time axis** — specify failure, stale/partial state, concurrency, retry, and recovery closure (`references/recovery-guards.md`).
6. **Guard boundaries with falsifiable checks** — back real-risk guards with negative controls; exception baselines stay shrink-only.
7. **Keep the governed path cheapest** — cut avoidable friction; recurring bypass signals excessive route cost.
8. **Metabolize or rot** — retire old entry surfaces and migrate dependents faster than entropy accumulates.

## 交接进入协议

受委托进入时直读本文件 State And Ownership 与命中分支参考（同会话已读免重复读取），直出架构结论、证据与放弃的替代方案，免附已读文件清单与公文块；源侧交接块含 `return_to` 时按其回传。

## References

Load only branch references matching the active state (none on Exit):

- `references/principles-detail.md` — full specification for Principles 1–8.
- `references/rule-rationale.md` — changing, auditing, replacing, or retiring a Keel rule.
- `references/task-routes-and-lenses.md` — formal routes (`greenfield_design`, `architecture_review`, `boundary_change`, `structural_refactor`), authority dimensions, and target scope.
- `references/surface-cutover.md` — fallback surface grading, de facto contracts, and cutover evidence.
- `references/recovery-guards.md` — recovery closure checklist, failure controls, guard sensitivity, and exception baselines.
- `references/rot-audit.md` — Governance audits of drift, bypass, exception growth, and leading indicators.
- `references/architecture-records.md` — authority, structure, and lifecycle of architecture records.

## Out of scope

Do NOT use Keel for implementation inside a fixed architecture, runtime debugging, tuning, test authoring, or restating an approved design as a new record. Route read-only code evidence to `coding-protocol`.
