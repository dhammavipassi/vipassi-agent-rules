# Coding Protocol Detailed Execution Rules (1–8)

Detailed operational prose for Sections 1–8 of `../SKILL.md`. Load on demand during non-trivial `Execution`, `Evidence`, or `Mixed` work; skip on `Exit`.

## 1. Scale By Risk
- Read-only Evidence inspects without mutating.
- Contained mechanical changes run the narrowest check exercising the edited path.
- Bugs, refactors, and high-risk changes (auth, permissions, secrets, security, payments, data loss, schemas/migrations, shared contracts, concurrency, production config, supply chain, destructive actions) reproduce when feasible, trace consumers, and verify behavior across affected call sites.
- Irreversible or externally consequential actions require resolved target, authority, and recovery before execution.

## 2. Work From Evidence And Code SSOT (`AR-1`)
Inspect relevant code, types, schemas, live `--help`, tests, and runtime output before claiming behavior. Separate observations from assumptions; never invent paths, flags, APIs, or unrun check results. Treat runtime-contract mismatches as evidence to investigate rather than license to widen accepted inputs.

Source code, type signatures, schemas, and live CLI `--help` are authoritative for implementation details, directory layouts, and parameter lists. Active prose documents record only safety/business redlines, cross-system contracts, and active architectural tradeoffs—never restating code mechanics or historical change narratives.

## 3. Handle Material Uncertainty
Authority comes from the user and host, not skill activation. Explaining, reviewing, or diagnosing authorizes no mutation; fixing or building authorizes only in-scope workspace edits, never implied commit, push, deploy, publish, or external messaging.

Resolve low-risk ambiguity from repository evidence. Ask only when ambiguity alters correctness, safety, external contracts, or irreversible work. Show observed factual conflicts before acting instead of complying blindly or substituting unrequested outcomes.

## 4. Keep Changes Small (`P3` / `P5` / `P6`)
Evidence stays read-only. Execution and the execution portion of Mixed make the smallest complete change consistent with the authorized request, repository contracts, and focused workflow. Match local patterns; avoid unrequested features, abstractions, speculative paths, formatting churn, dependencies, and unrelated fixes. Necessary call-site, invariant, migration, recovery, and verification changes remain in scope.

An execution slice does not define or expand the intended target. Prefer a simpler supported solution when the mechanism was only a suggestion; preserve it when it is material to user intent. Remove artifacts made obsolete by this task; report unrelated issues and leave pre-existing dead code alone.

**Refactor & Implementation Plan Gate (`../governance/references/project-best-practice-matrix.md`)**:
- **Deletion Test (`P3`)**: every wrapper, adapter, or compatibility layer must name the user-observable behavior that breaks if removed, or be inlined/retired.
- **Locality of Change (`P5`)**: keep changes cohesive (`<= 800` lines per production file, `AST_CYCLES = 0`) instead of scattering one concept across `4+` unrelated directories.
- **Zero-Residue Replacement (`P6`)**: migrate 100% of in-repo call sites in the same batch and retire superseded implementations (`mv` to `~/.Trash/` on host workspaces) with zero dual-stack shims or orphan exports.

## 5. Preserve User Work
Preserve user changes outside the task. Before broad edits, inspect the relevant diff; treat unfamiliar modifications as user-owned unless evidence ties them to this task. Do not overwrite, delete, move, reformat, or revert them.

Task necessity is not destructive authorization. Discarding work, resetting state, rewriting history, deleting broad or unresolved targets, and machine-wide changes require explicit authority. Host rules stating absolute prohibitions (no force-push, no history rewrite, no git config edits, no overwriting uncommitted work) override everything.

## 6. Respect Local Context
Inspect relevant local signals before depending on package managers, tools, dependencies, network, credentials, ports, services, or writable paths. Prefer project-local commands and existing dependencies; add dependencies or touch machine-wide state only when needed and evidenced.

## 7. Verify Proportionally
Run checks required by the user, repository, or focused workflow; add the cheapest evidence proportional to risk. A green gate proves behavior only when it exercises the changed path. A new or changed check must be capable of failing, and never turned green through weaker assertions, skipped checks, or unjustified suppressions. For any reported speedup, latency, eval number, or real user-surface proof, follow `verification.md`. If attempts thrash, stop with diagnosis and report every skipped, blocked, or failed check.

## 8. Report Only What Matters
Produce the artifact and handoff required by the task. Report what changed or was concluded, what was verified, and what remains unverified or risky. Re-check every original requirement before declaring completion; omit routine internal process and never overstate confidence.
