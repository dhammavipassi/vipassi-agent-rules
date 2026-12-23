# Verification

Repository policy and focused testing or debugging workflows own commands and completion.

## Choose Evidence

Identify the changed path and observable. Prefer the narrowest reliable seam: public output, state transition, protocol effect, or another stable observable. Treat a source shape, private call sequence, or incidental snapshot as supporting evidence unless that representation is a declared contract or guard target; name it and scope the claim.

For cross-module or external-integration changes reviewed by an independent agent, pass the diff/snapshot without the author's conclusion and verify three concrete questions: who else calls the modified functions, whether external program integrations have real runtime receipts, and whether the same defect pattern exists elsewhere.

## Prove Sensitivity

A new or changed evidentiary check needs one credible negative control:

- observe the pre-fix failure;
- temporarily revert or mutate behavior;
- plant a scoped violation; or
- use a known violating input.

Confirm the intended failure, then restore the exact pre-control state, including every pre-existing user change. Before counting a mutation or negative control as caught, prove the unmodified baseline executes and passes—never count syntax, import, or harness setup errors as caught regressions. If no safe control exists, report green without proved sensitivity.

Derive expected behavior from the request or authoritative contract. A characterization names the behavior frozen and why; copied current output alone is not a specification.

## Admit Suppressions Narrowly

Admit a suppression only when the source is immutable within the authorized task and repository policy recognizes the boundary, owner, and removal path. Use the narrowest mechanism and record at the site:

- source and why it cannot be corrected;
- owner and removal condition; and
- residual risk or coverage gap.

Otherwise fix the cause or return the failure. Baseline growth, a skipped check, weakened assertion, or analysis-scope escape is a suppression regardless of label.

## Vet Performance & Eval Numbers

Apply before reporting or acting on any speedup, latency, throughput, or eval number (a speedup/regression claim or choice between options is never a single-run ballpark):

1. **Claim first**: write down the exact sentence you intend to ship and inspect what the harness actually times, counts, and ignores.
2. **Name the limiter**: profile in a separate unmeasured run (`top`/profiler/I/O/syscall) and map the bottleneck to source; also verify the load generator is not saturating first.
3. **Production-tuned parity**: compare both sides under production flags, builds, batching, pool/cache states, and identical inputs—never pit a tuned build against untuned defaults.
4. **Physical & Amdahl sanity check**: compare throughput against hardware limits and confirm speedup does not exceed the changed component's share of total runtime.
5. **Count errors & validate output**: verify non-error exit/HTTP counts and output correctness, not mere presence (fast failures distort timings).
6. **Repeat alternating**: run `>= 5` alternating A/B trials (`A, B, A, B...`) and report median + range; a delta inside run-to-run variance is no measurable difference.
7. **Prove the work happened & matters**: confirm lazy/async/JIT-elidable work actually executed inside the timed window, and state end-to-end user-path share alongside any micro-benchmark.

If the limiter is unknown, one side was untuned, fewer than 5 alternating trials ran (a single run is only an unverified ballpark, never proof of speedup), or error/work-executed checks were skipped, report the verdict as **inconclusive** and name the exact gap.

## Real User-Surface Proof

- Exercise the real user-facing path (CLI, UI, HTTP/IPC surface) rather than private setters or test-only shortcuts; mock only at boundaries already isolated in production.
- Capture both the action and observable end state plus side effects (files written, DB rows, exit codes); verify what any `--dry-run` or test mode actually skips rather than trusting its flag name.
- Cleanup must tear down only instances/scratch created by the run and must preserve proof artifacts at a named path.
