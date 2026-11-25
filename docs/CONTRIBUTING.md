# Contributing

Contributions to PenBen Tool Of Everything are welcome. This document explains how to contribute.

## How to contribute

1. Fork the repository.
2. Create a branch for your change from `main`.
3. Make your changes. Test them on Linux, and on Windows for the Windows variant.
4. Commit with a conventional commit message, for example `docs:`, `feat:`, `fix:`, `chore:`, `style:`, `refactor:`.
5. Push your branch and open a pull request against `main`.

## Commit message style

Use conventional commit types without emojis:

- `docs:` for documentation changes
- `feat:` for new features
- `fix:` for bug fixes
- `chore:` for maintenance tasks
- `style:` for formatting changes
- `refactor:` for code refactors

Example:

```
docs: improve README and project documentation
```

Do not include emojis in commit messages, file content, or documentation. This is a public repository and commit messages should remain plain text.

## Code style

- Add docstrings to public functions.
- Keep menu options and behavior consistent across versions where sensible.
- Preserve existing files; do not delete content that other versions may rely on.
- Mark simulated or placeholder features clearly in comments and documentation.

## Documentation

- Keep README.md updated when features change.
- Add details to docs/USAGE.md, docs/SCRIPTS.md, docs/SAFETY.md as needed.
- Update docs/CONTRIBUTING.md when the contribution process changes.

## Reporting issues

When reporting an issue, include:
- The operating system and version
- The script file and version being used
- The steps to reproduce
- The expected and actual behavior

## License

By contributing, you agree that your contributions will be licensed under the Apache License 2.0, the same license as the project.
