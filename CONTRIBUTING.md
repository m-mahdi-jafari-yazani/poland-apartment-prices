# Contributing

## Commit Messages

Every commit follows this format:

```text
type(scope): short description
```

### Types

| Type | Use for |
|---|---|
| `feat` | New script, analysis step, or functionality |
| `fix` | Correcting a bug or a wrong result |
| `refactor` | Restructuring code without changing its behavior |
| `docs` | Documentation only |
| `test` | Adding or updating tests and checks |
| `chore` | Setup, dependencies, and configuration |

### Scope

The scope is optional and names the affected part of the project, such as
`data`, `analysis`, `report`, or `setup`.

### Rules

- Write in English.
- Use the imperative present tense: "add", not "added" or "adds".
- Start the description with a lowercase letter and do not end it with a period.
- Keep the first line under 72 characters.
- Make one logical change per commit.

### Examples

```text
feat(data): add dataset download script
fix(analysis): remove duplicate listings before splitting
docs(readme): add setup instructions
chore(setup): add gitignore
```