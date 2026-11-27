# Conventional Commits

A widely used commit message style (especially common in JS/TS repos). This file is a reference for course exercises and practice work in this repo.

```
<type>(optional scope): <short summary>
```

The **type** describes *what kind of change* it is — not how important it is. Use it consistently so history stays readable and changelogs/releases stay predictable if you add them later.

---

## Types

| Type       | Use when |
|-----------|----------|
| `feat`    | User-facing feature (something the product can do) |
| `fix`     | Bug fix |
| `docs`    | Documentation only |
| `style`   | Formatting only (no logic change) |
| `refactor`| Code change that's not a feature or fix |
| `test`    | Tests only |
| `chore`   | Tooling, maintenance (deps, configs, scaffolding, CI) |
| `build`   | Build system / bundling / packaging changes |
| `ci`      | CI pipeline changes |
| `perf`    | Performance improvements |

---

## Recommended standard

Use these **minimal types** for most repos:

- `feat`, `fix`, `chore`, `docs`, `refactor`, `test`

That set is enough for most projects and works well with changelogs/releases if you add them later.

---

## Examples

### `chore` — setup and tooling

Use `chore` for scaffolding, config, and repo structure (not yet a "product feature"):

- `chore: scaffold nextjs app`
- `chore: add health endpoint`
- `chore: scaffold nextjs app and health route`
- `chore: add .gitignore for python course exercises`

### `feat` — user-facing behavior

Use `feat` once the code actually does something real:

- `feat: add /api/solve endpoint`
- `feat: add anonymous quota limits`
- `feat: render runbook result UI`
- `feat: add weekly practice questions script`

### Other types (when needed)

- `fix: resolve crash when payload is empty`
- `docs: update runbook usage`
- `docs: add week 2 exercise notes`
- `refactor: extract solver into separate module`
- `test: add unit tests for health endpoint`

---

## Applying it to course exercises

For this repo (Term 1, Python), a simple habit works well:

| Situation | Type to use |
|-----------|-------------|
| Adding a new exercise file / new script | `feat` |
| Fixing an exercise that errors out | `fix` |
| Adding notes, READMEs, or this file | `docs` |
| Reorganising files or renaming a module | `chore` or `refactor` |
| Rewriting a solution without changing output | `refactor` |
| Adding tests for an exercise | `test` |

Examples:

- `feat: add week 2 practice questions`
- `fix: handle empty input in practice question 3`
- `docs: add week 3 lecture notes`
- `refactor: extract input validation into helper function`
- `chore: add .gitignore`

---

## Quick rules

- Keep the summary short, imperative, and lowercase: `fix: handle empty input`, not `Fixed the empty input bug`.
- No period at the end of the summary.
- Add a scope only if it helps: `feat(week2): add loop exercises`.
- One logical change per commit.
- If more detail is needed, leave a blank line after the summary and write a body.
