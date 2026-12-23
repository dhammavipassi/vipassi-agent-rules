---
name: coding-protocol
description: "工程代码执行与证据门禁协议：改代码、调试、代码审查、契约变更、实现计划与 Git 提交（Risk-scaled repo execution & code-evidence protocol for contract changes, debugging, code review, implementation plans, and Git mutation）. 边界：纯架构设计→keel；纯文案或状态汇报退出。"
---

# Coding Protocol

A low-friction protocol for reliable repository execution and code-evidence work. Run it in the background; surface only decisions, blockers, verification, and material risk.

## Applicability Gate

Select exactly one state in order before reading references:

- **Mixed** — combines Execution/Evidence with another workflow; apply this protocol only to the repo-execution/code-evidence slice.
- **Execution** — authorized repository mutation or implementation planning (a plan authorizes planning, not mutation).
- **Evidence** — read-only code diagnosis or code review without mutation authority.
- **Exit** — neither execution nor code-evidence; stop using this protocol and route to the owning workflow.

## Out of scope

NOT for architecture-only judgments, open design choices, or long-lived architectural health (`keel`). NOT for explanation, contract-preserving prose, or status reporting. NOT for authorizing mutation on the user's behalf.

## Composition

Repository evidence supplies local facts; host rules (`~/.config/ai-instructions`) supply precedence and required gates. Contained fixes run as `[action] -> [check]`; multi-unit audits follow rolling atomic `object × dimension` checklists (`AR-2`) with objective receipts per unit.

## Core Execution & Evidence Rules (1–8)

Full operational clauses live in `references/execution-rules.md`:

1. **Scale by risk** — read-only Evidence never mutates; high-risk edits (auth/secrets/data loss/schemas/contracts/concurrency/destructive ops) reproduce, trace consumers, and verify affected call sites; irreversible actions require resolved target, authority, and recovery.
2. **Evidence & Code SSOT (`AR-1`)** — verify code, types, schemas, live `--help`, and runtime output before claiming behavior; active docs record only redlines, contracts, and tradeoffs.
3. **Material uncertainty** — fixing/building authorizes in-scope edits only (never implied commit, push, deploy, or publish); surface factual conflicts instead of guessing.
4. **Keep changes small (`P3`/`P5`/`P6`)** — wrappers must pass the Deletion Test (`P3`); keep cohesive modules (`<= 800L`, `AST_CYCLES = 0`, `P5`); replacement refactors migrate 100% of call sites in one batch with zero dual-stack shims (`P6`).
5. **Preserve user work** — inspect diffs first; never overwrite/revert unrelated user edits; host Git redlines (no force-push, no history rewrite, no git config edits) are absolute.
6. **Respect local context** — prefer project-local commands and existing dependencies; touch network/services/dependencies only when evidenced.
7. **Verify proportionally** — checks must actually fail on regression; never weaken assertions or skip gates; benchmark/eval claims and real user-surface proof follow `references/verification.md`.
8. **Report only what matters** — state what changed, real command evidence, and unverified/residual risk.

## Acceptance, Blocking, And Fallback

- **Acceptance**: required checks and changed execution paths pass with real command output and exit codes; unrelated user edits remain untouched.
- **Blocking**: halt before irreversible, destructive, or credential-gated actions when target, authority, or recovery is unresolved.
- **Fallback**: if two fixes under the same premise fail, stop mutating, state the invalidated assumption, and re-diagnose from evidence.

## 交接进入协议

受委托进入时先判 Applicability Gate（同会话已读免重复读取：涉及验证负控或性能指标直读 `references/verification.md`），按对应风险档执行并直出变更、实测回执与残留风险，免附交接礼仪块；有 `return_to` 时按其回传。

## References

Load only what applies (neither on Exit):

- `references/execution-rules.md` — full operational details for Rules 1–8 (`AR-1`, `P3`/`P5`/`P6`).
- `references/verification.md` — designing evidentiary checks, negative controls, vetting performance/eval numbers, or proving real user-surface behavior.
- `references/rule-rationale.md` — only before changing or auditing this protocol's rules.
