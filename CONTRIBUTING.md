# Contributing

Thanks for helping with this project.
By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Setup

Requirements and installation steps are in the [readme](readme.md).

## Before you start

- For bugs and small fixes, open a pull request directly.
- For large changes, open an issue first to agree on the approach.

## Branches

Create your branch from `main`, named `<type>/<short-description>`, such as `fix/login-timeout`.

## Style

- Follow `.editorconfig`.
- Follow the naming and folder structure already used in the project.

## Commits

```
<TYPE>: <Description>

Optional body explaining why and how.

Changelog:
    - Some change

Refs: <TICKET/SPEC>
```

- Add `!` after the type for breaking changes, such as `FIX!:`.
- Common types are `BUILD`, `CHORE`, `CI`, `DOCS`, `FEAT`, `FIX`, `PERF`, `REFACTOR`, `SECURITY`, `STYLE` and `TEST`.
- `Refs` is only needed when there is a ticket or spec.

## Pull requests

- Describe what changes and why.
- Keep one topic per pull request.
- Link the related issue, ticket or spec.
- Update the documentation and `CHANGELOG.md` when the change affects users.

A maintainer usually reviews within a few days.

## License

Contributions are published under the license of this project, see [LICENSE](LICENSE).
