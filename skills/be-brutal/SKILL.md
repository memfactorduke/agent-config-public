---
name: be-brutal
description: Brutally trim bloated unit-test suites (often 80-90%), delete dead code, and push verification into deterministic static analysis, architecture checks, high-leverage integration/E2E/property/contract tests, and mutation checks. Use when the user says "/be-brutal", "be brutal", "there are way too many tests", or asks to replace bloated unit tests with deterministic safety and behavior checks.
---

# Be Brutal

Push verification from bloated, mock-heavy unit tests into deterministic codebase controls — types, static analysis, architecture checks, dead-code removal, and a lean suite of real behavior tests proven by mutation checks. Based on Lauren Tan's (`@poteto`) deterministic software engineering checklist.

The goal is **fewer, stronger checks** that catch real bugs fast, not lower confidence. If a test's value is unclear, omit it and keep moving. Never sacrifice security, isolation, or fail-closed invariants; move them to stronger boundaries or static checks instead.

## 1. Measure the baseline

Before deleting anything, record exact numbers so you can prove the before/after delta:

- Test count, test file count, test LOC, mock/monkeypatch count, and full-suite runtime.
- Static analysis state: type-checker diagnostics, linter errors, and dead-code hits.
- CI commands from the repo's workflow files so you match what actually runs.

Audit every test file and classify each test into:

- **Delete**: tests dead or unreachable code, tests implementation details/internals, mocks out the very behavior it claims to verify, duplicates another test, or tests trivial getters/constants/wrappers.
- **Move to static/safety checks**: import boundaries, layering, banned patterns, schema/config validation, asset invariants, type constraints.
- **Consolidate into behavior tests**: real end-to-end flows, integration tests, contract tests, golden/snapshot tests, and property/fuzz tests.

## 2. Tighten codebase shape and delete dead code

Make the right thing the easy thing, and remove stale patterns agents might copy:

- Delete dead functions, unused classes/exports, legacy aliases, and unreachable branches (verify with a dead-code scanner like `vulture`, `knip`, `ts-prune`, or compiler warnings plus repo-wide search).
- Tighten types to make illegal states unrepresentable instead of writing unit tests for impossible inputs.
- Prefer deep modules with clear boundaries over fragmented helpers that require white-box mocking.

## 3. Push checks into static analysis

Catch everything a computer can verify before anything runs:

- Run the stack's strict type checker (`ty`, `mypy`, `pyright`, `tsc --noEmit`, `go vet`, `cargo clippy`, etc.) and drive diagnostics to **0** without blanket ignore-comment spam (`# type: ignore`, `as any`, `@ts-ignore`).
- Run the repo's linter and formatter cleanly (`ruff`, `eslint`, `biome`, etc.).
- Encode architectural rules (layer/import boundaries, forbidden calls, isolation prefixes, fail-closed contracts) as fast AST/static tests so they run in milliseconds.

## 4. Consolidate the test suite brutally

Target cutting roughly **80–90% of test count** (typically replacing dozens of fragmented unit-test files with a handful of cohesive behavioral suites):

- **End-to-end and integration tests**: exercise real pipelines, HTTP servers, CLIs, workers, and storage end to end. Mock only true external network/API boundaries.
- **Contract and golden/snapshot tests**: verify external API request/response schemas, serialization formats, and rendered outputs.
- **Property-based and fuzz tests**: replace hand-written edge-case matrices for parsers, compilers, schedulers, and state machines with randomized/property checks.
- **Safety and failure-mode tests**: keep every real guard — auth/access control, secret redaction, SSRF/path traversal, idempotency, crash/retry recovery, and fail-closed readiness.
- Collapse parametrized Cartesian explosions into fast loops inside a single focused test when individual test IDs add noise without diagnostic value.
- Stop once the smallest useful verification is in place. Do not circle through speculative test refinements or open test-only PRs without clear risk reduction.

## 5. Prove it with mutation checks

A smaller suite must prove it still catches real bugs:

- Run the repo's mutation testing tool if one is configured, or run a targeted mutation spot-check across **5–6 core subsystems** (e.g., break an auth/allowlist check, disable a fail-closed guard, violate an invariant or boundary condition, corrupt a pricing/math calculation).
- Confirm the new test suite kills **100%** of injected mutants. If any mutant survives, strengthen the relevant behavior or static check until it fails.
- Revert every mutant cleanly and verify with `git diff` that no mutant code remains.

## 6. Verify and report

Run the full CI check set after your final edit:

1. Full test suite (0 failures, 0 unintended skips) and total runtime.
2. Type checker (0 diagnostics).
3. Linter (0 errors).

Hand back a concise before/after table with exact numbers and command proof:

- Test count, test files, test LOC, and mock/monkeypatch count
- Dead source code removed
- Type-checker and linter diagnostics (before → after)
- Mutation spot-check results (mutants injected vs. killed)
- Full-suite pass output and runtime

## Guardrails

- Never cheat by skipping, marking `xfail`, or weakening assertions just to hit a reduction number.
- Never mask type errors with blanket ignore comments or `any` casts.
- Never delete coverage for security boundaries, data integrity, or fail-closed production guards without replacing it with an equal or stronger check.
- Keep all work on a clean branch; verify zero leftover temp files or mutated source before committing.
