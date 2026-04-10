# Contributing

Thanks for your interest in contributing.

## Workflow

1. Fork the repository.
2. Create a feature branch.
3. Make focused changes.
4. Open a pull request with a clear description.

## Local setup

Use `SETUP.md` to configure OpenFOAM and Python.

## Branch naming

- `feat/<short-description>`
- `fix/<short-description>`
- `docs/<short-description>`

## Commit style

Use concise, descriptive commit messages, for example:

- `docs: improve setup instructions for WSL`
- `fix: remove hardcoded base path in convergence script`
- `chore: add portable case runner`

## Pull request checklist

- [ ] Change is scoped and focused.
- [ ] Docs updated if behavior or usage changed.
- [ ] No machine-specific absolute paths added.
- [ ] Basic run/test completed for affected case or script.
- [ ] Large generated artifacts are excluded unless intentionally needed.

## Coding guidelines

- Prefer relative paths in scripts.
- Keep scripts runnable from repo root or the target case directory.
- Add short comments only where logic is non-obvious.
- Preserve existing case results unless the change explicitly regenerates them.

## Reporting issues

When filing an issue, include:

- What you ran (command and folder)
- Expected behavior
- Actual behavior
- Relevant log excerpt
- OS + OpenFOAM version
