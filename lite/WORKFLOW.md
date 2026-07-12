# AI Development Context Framework Lite — Development Workflow

This workflow turns a product discussion into a small, repeatable development loop. It uses `SPEC.md`, `CLAUDE.md`, and `TODO.md`.

## Phase 1: Requirements

Complete these steps before implementation:

1. Discuss the user, problem, and desired outcome.
2. Clarify the core modules and interaction flow.
3. List boundary conditions, failure paths, and recovery behavior.
4. Confirm the technology constraints.
5. Mark the MVP scope and deferred scope.
6. Run `spec-gen-lite` to create `SPEC.md`.
7. Review the SPEC, then run `project-init-lite` to create `CLAUDE.md` and `TODO.md`.

### Copy-ready requirements prompt

```text
Review our product discussion before generating files.
Confirm the target user, core modules, boundary conditions, technology constraints, and MVP scope.
List any missing decisions, then generate SPEC.md with spec-gen-lite after I answer.
```

## Phase 2: Development

Select one TODO item. Complete its implementation, checks, constraint review, and progress update before selecting another item.

### Single-task prompt

```text
Start TODO item 【Phase X: task name】.
Rules:
1. Work on this item only.
2. Update TODO.md when its status changes.
3. Run the repository's available checks after implementation.
4. Compare the result with every applicable rule in CLAUDE.md.
5. Explain the result in plain language.
6. List every created or modified file.
```

### Validation prompt

```text
Show the checks you ran, their results, and the paths covered.
List any untested path or remaining uncertainty explicitly.
```

### Constraint-review prompt

```text
Read CLAUDE.md again and check this change against each applicable guardrail.
Report the evidence for every item and identify any exception that needs approval.
```

### Commit prompt

```text
Review the current diff and commit only the completed TODO item.
Use the repository's configured commit-message convention and report the commit hash.
```

## Phase review

When every item in one phase is complete, run a broader review:

```text
Review the completed phase against SPEC.md and CLAUDE.md.
Run the available project checks.
List completed capabilities, remaining work, known defects, and the next phase entry point.
Update TODO.md with the verified result.
```

## Operating rules

1. Keep one TODO item active at a time.
2. Split `[L]` work when it contains separable steps.
3. Split every `[XL]` item and ask for approval before implementation.
4. Record task progress in `TODO.md` as work changes.
5. Keep requirement changes visible in `SPEC.md` and obtain approval before changing the MVP boundary.
6. Treat the generated guardrails as instructions that require Agent compliance.
