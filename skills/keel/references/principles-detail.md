# Keel Core Principles (Detailed Specification)

Detailed operational prose for the 8 load-bearing principles summarized in `../SKILL.md`. Load on demand during `Decision`, `Judgment`, or `Governance` work; skip on `Exit`.

## 1. Keep The Spine Small
Map only applicable load-bearing points in repository-native terms; state why plausible points are omitted instead of inventing stages. Multiple execution mechanisms may coexist when boundary contracts hold. Adding or changing a load-bearing point or top-level concept requires explicit jurisdiction, blocker/force addressed, reconciliation rule, and the path it changes or retires.

## 2. Grade Every Surface
Grade concrete exports, fields, flags, persisted schemas, and consumer-relied observables by their compatibility promise (`surface-cutover.md`). Choose the narrowest viable promise. Public, persisted, and cross-boundary surfaces require an explicit version, migration, or authorized clean-break cutover (authority, consumer/data scope, old-entry retirement, recovery).

## 3. Declare Authority, Writers, And Projections
Use the simplest supported model per material fact: separate **fact authority**, **decision authority**, **accountable owner**, **writers/admission**, and applicable **partition / replica / commit / conflict / recovery** dimensions (`task-routes-and-lenses.md`). Writing grants neither ownership nor truth authority. Declare projections separately from authoritative sources and update them via their regeneration path.

## 4. Own Boundaries And Target Scope
Assign clear accountability per boundary (including what an owner **does not own** when adjacent duties blur; joint ownership declares jurisdiction and tie-break). Cross boundaries via public surfaces or assembly seams; share semantics only when neutral accountability belongs there. Separate local outcome, reusable family seam, and first tranche (`task-routes-and-lenses.md`), preferring bounded, tool-enumerable entry surfaces.

## 5. Design The Negative Path And The Time Axis
Define behavior or explicit unknowns only for plausible negative/time-axis cases (failure, partial/stale state, cancellation, timeout, duplication, concurrency, uncertain commit, retry, restart, replay). Scale controls by reversibility and close recovery with trigger, authority/owner, repair/rollback action, terminal invariant, evidence, and escalation (`recovery-guards.md`).

## 6. Guard Boundaries With Falsifiable Checks
Keep a traceable reason per material rule. Add a falsifiable guard or auditable review only when violation carries real risk, backed by negative-control evidence (`recovery-guards.md`). Keep exception baselines shrink-only; growth or scope-moves require authority, narrow scope, owner, review trigger, and removal condition. Retire a rule only when a simpler invariant holds or its failure mode is obsolete.

## 7. Keep The Governed Path Cheapest
Cut avoidable route friction without weakening safety, security, privacy, or product policy. Recurring bypass signals excessive route cost; contain active risk immediately while repairing durable path economics.

## 8. Metabolize Or Rot
Metabolize drift, migration, and deletion faster than entropy accumulates. Every new noun or layer must remove more ambiguity than it adds and name what it retires (or record justified net growth, owner, and review trigger). Retirement closes entry surfaces, migrates/retires dependents, and preserves behavioral evidence outside old code.
