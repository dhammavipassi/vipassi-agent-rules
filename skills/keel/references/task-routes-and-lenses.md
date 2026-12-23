# Task Routes And Lenses

This file contains branch-specific concerns only. SKILL.md owns working-state
selection, the constructive loop, Closed/Open completion, and sections 1–8.

## Task routes

Choose a route after the working state and initial framing are clear. A route
organizes deeper evidence; it does not preselect a solution or require a new
artifact. If another route contributes a material concern, import that concern
without duplicating the full route.

| Route | Use when | Branch-specific concern |
| --- | --- | --- |
| `greenfield_design` | **Decision:** goals and external constraints exist without inherited repository architecture | apply SKILL.md's greenfield evidence rule; state assumptions, decision authority, and the cheapest way to test the result |
| `architecture_review` | **Judgment:** a design, RFC, change set, or existing system needs a load-bearing adequacy, conformance, feasibility, or integration verdict | map material claims to evidence or explicit unknowns, preserve focused ownership, and transition to Decision before proposing authorized improvements |
| `boundary_change` | **Decision:** a contract, schema, export, flag, entry surface, or compatibility promise is added, widened, moved, or removed | identify affected consumers, decision authority, compatibility or cutover commitment, and proportionate verification |
| `structural_refactor` | **Decision:** a load-bearing module or seam is split, merged, moved, rewritten, or generalized | apply SKILL.md's Target scope rule; preserve contracts and the deletion path |

Complete a selected route only when its branch-specific concern appears in the result or is recorded as an Open unknown. Treat SKILL.md sections 1–8 as the sole source of cross-cutting obligations.

If evidence reopens a materially different direction, return to comparison
instead of finishing the current route by inertia.

## Rewrite branch

For a `structural_refactor` that proposes a rewrite, apply SKILL.md's Target
scope rule, derive the target terminal invariant from representative evidence,
and start with the smallest independently replaceable implementation slice and
its preserved contracts. Expand only when a bounded migration cannot close
safely or carries greater evidenced migration or recovery risk.

A whole-target replacement is supported only when the target is bounded; its
surfaces, dependents, state, and preserved contracts are known; acceptance
evidence maps those contracts and the terminal invariant; runnable rollback or
retreat evidence exists; and representative, materially distinct smaller slices
do not reach the same invariant at equal or lower evidenced risk. Do not require
proof against unbounded hypothetical slices.

## Authority Dimensions And Target Scope

When section 3 or section 4 concerns apply, declare only the dimensions that actually exist and keep them independent:

- **Fact authority** — source or rule determining accepted truth; an artifact projecting one fact while authoritatively recording another declares each relation separately and regenerates projections from their source.
- **Decision authority & accountable owner** — actor allowed to approve a load-bearing choice versus owner accountable for semantics, policy, lifecycle, and escalation (joint accountability declares jurisdiction and tie-break).
- **Writers, admission, partition, replica, commit, and conflict** — who may propose mutations and via which route; partition jurisdiction and transfer rules; replica provenance and read freshness; commit ordering/visibility/quorum; conflict detection and convergence rule. Multi-writer admission and replication never replace an authority model.

**Target scope** — Separate the requested local outcome, any proposed reusable seam or family, and the first implementation tranche. Take scope from the request or an authoritative scope source rather than sample count or code shape. When broader family scope is authorized, test the seam against materially distinct members without migrating them; when unresolved scope can change the decision, keep broader reuse unclaimed and return the cheapest clarification or reversible experiment.

## Optional review prompts

SKILL.md sections 1–8 are the source of these concerns. Ask only questions whose
answers can change the recommendation or a material risk:

- Which concrete surfaces carry compatibility promises?
- Which authority, ownership, writer, dependency, or projection relations
  actually exist?
- Which negative or time-axis outcome could invalidate the direction?
- Which guard, migration, recovery, or deletion evidence is necessary at this
  blast radius?
- What new concept or layer is added, what does it retire, and is a simpler
  direction still viable?

Group inapplicable concerns without producing an empty matrix.
