# Contributing to UbeBooks

Thanks for your interest in improving UbeBooks! Bug reports, fixes and improvements are welcome.

## Before you start

- For bugs, open an issue with steps to reproduce, what you expected and what happened.
- For new features or larger changes, open an issue first so we can agree on the approach
  before you spend time on it.
- Security issues: don't open a public issue. See [SECURITY.md](SECURITY.md).

## Development setup

Follow [Running it locally](README.md#running-it-locally) in the README, then install the
pre-commit hooks:

```
uv run pre-commit install
```

## Making a change

1. Fork the repo and create a branch from `main`.
2. Make your change. Keep pull requests focused on one thing.
3. Add or update tests, and make sure the suite passes:
   ```
   docker compose exec django pytest
   ```
4. If you changed models, include the migration
   (`docker compose exec django python manage.py makemigrations`).
5. Add a line to the `[Unreleased]` section of [CHANGELOG.md](CHANGELOG.md) if users would notice the change.
6. Open a pull request describing what changed and why.

## Conventions

- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/)
  (`feat:`, `fix:`, `refactor:`, `chore:`, `docs:`, `test:`).
- Python is formatted and linted with ruff, templates with djlint (pre-commit runs both).
- New Django apps go in `apps/`, project configuration in `config/`.
- Tax computations must match BIR rules. Link the BIR form, issuance or regulation your change relies on.

## License

By contributing, you agree that your contributions are licensed under the project's
[license](LICENSE.md).
