# Recovery And Guards

Repository requirements and focused workflows own concrete recovery or guard mechanisms and verification execution; this file supplies branch-specific control choices.

## Recovery Closure Checklist

Classify material side effects as reversible, compensable, or irreversible and close each applicable negative or time-axis path with:

1. detection or trigger;
2. decision authority and recovery owner;
3. rollback, forward repair, or reconciliation action;
4. terminal invariant and completion evidence; and
5. escalation when convergence fails.

## Select Controls From Failure

- Retry or duplicate: idempotency, deduplication, confirmation, or receipt.
- Uncertain commit, stale view, or partition: authoritative status, freshness or degraded-mode rule, reconciliation, and convergence owner.
- Partial work or failed cutover: rollback, resumable migration, compensation, or repair queue.
- Ordering or concurrent conflict: version rule, detector, merge, tie-break, or escalation.

Guard evidence shows a known or safely planted violation fails, the exact pre-control state passes after restoration, and scope cannot be escaped. Record the guard owner and freshness trigger; track real violations separately. Exception growth records decision authority, scope, reason, owner, review trigger, and removal condition. A review-only guard names the review event, retained evidence, and escalation.
