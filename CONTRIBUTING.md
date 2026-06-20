# Contributing to DARIOS AI

Thank you for contributing. This project follows a structured workflow to keep `main` stable and development active on `develop`.

## Branch workflow

1. Create a branch from `develop`:
   - `feature/<short-description>` — new features
   - `fix/<short-description>` — bug fixes
   - `docs/<short-description>` — documentation only
   - `chore/<short-description>` — tooling, CI, deps

2. Make focused commits with clear messages:
   ```
   feat(desktop): add Mist Core listening animation
   fix(backend): handle Ollama connection timeout
   docs: update architecture diagram
   ```

3. Open a pull request into `develop` (or `main` for hotfixes only).

4. Ensure CI passes and request review.

5. Squash or merge per maintainer preference — linear history preferred on `main`.

## Commit message format

```
<type>(<scope>): <subject>

[optional body]
```

**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`

**Scopes:** `desktop`, `backend`, `docker`, `docs`, `ci`

## Development setup

See [README.md](../README.md#quick-start).

## Code standards

- **Python:** Follow PEP 8; use type hints; format with `ruff` / `black`
- **TypeScript:** ESLint + Prettier; strict TypeScript where possible
- **Secrets:** Never commit `.env`, API keys, or credentials
- **Privacy:** Default to local-only; document any network calls

## Pull request checklist

- [ ] Branch is up to date with target branch
- [ ] CI passes
- [ ] New features have tests where applicable
- [ ] Documentation updated if behavior changed
- [ ] No secrets or large model files committed

## Issues

Use GitHub issue templates for bugs and feature requests. Include:

- Steps to reproduce (bugs)
- Expected vs actual behavior
- Environment (Windows version, Docker version, etc.)

## Questions

Open a GitHub Discussion or issue with the `question` label.
