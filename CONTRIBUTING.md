# Contributing to clipy

Thanks for your interest in clipy. This is a small, personally maintained project, so contributions are
welcome but **selective**. Reading this page first will save both of us time.

By taking part, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## What I'm looking fof

| Contribution | Welcome? |
| --- | --- |
| Bug fixes (with a test that reproduces the bug) | Yes, open a PR directly |
| Small improvements, typo and documentation fixes | Yes, open a PR directly |
| New features or API changes | Open an issue first and wait for a reply |
| Large refactors | Open an issue first and wait for a reply |
| Security problems | Do **not** open a public issue, see [SECURITY.md](SECURITY.md) |

clipy is meant to stay lightweight, so a PR may be declined even when it works well, if it takes the project
in a direction I don't want to maintain. Asking in an issue first avoids wasted work.

## Reporting bugs and suggesting ideas

Please use the [issue templates](.github/ISSUE_TEMPLATE) and search existing issues before opening a new one.
A good bug report includes:

- what you did, what you expected, and what happened instead
- the smallest code that reproduces it
- your clipy version, Python version, and operating system

Write issues and pull requests in **English**.

## Using clipy as a submodule

clipy is consumed as a git submodule, and the submodule checkout is read-only by design. Do not edit files
inside `libs/clipy` (or wherever you added it) in your own project. To contribute, fork this repository and
work in your fork as described below. To customize behavior for your own project, build on clipy's classes in
your own files instead.

## Development setup

You need **Python 3.12 or newer** and [uv](https://docs.astral.sh/uv/).

```bash
# 1. Fork the repository on GitHub, then clone your fork
git clone https://github.com/<your-username>/clipy.git
cd clipy

# 2. Create the environment and install the dev dependencies
uv sync

# 3. Run the tests
uv run pytest
```

You can try the library with the runnable example:

```bash
uv run python example/basic_cli.py
```

## Branches

| Branch | Purpose |
| --- | --- |
| `main` | Released versions only. Please do not open PRs against it. |
| `develop` | Ongoing development. **Open your PRs against `develop`.** |

Create your own branch from `develop`, with a short kebab-case name that says what it does, for example `feat/cli`.

## Making a change

1. Create a branch from the latest `develop`.
2. Keep the change focused: one fix or one idea per pull request.
3. Add or update tests in `tests/`. A bug fix should include a test that fails without the fix.
4. Update the documentation and the example if the behavior changes.
5. Run `uv run pytest` and make sure everything passes.
6. Open a pull request against `develop` and fill in the pull request template.

## Code style

There is no automatic formatter or linter yet, so please follow the style already used in
`src/clipy/clipy.py`:

- Type hints on function signatures, and docstrings on public classes and functions.
- Keep the code readable and simple; clipy aims to be easy to learn.
- Use `_single_underscore` names for internals that are not part of the public API.
- Don't add third-party runtime dependencies. clipy currently has none, and that is intentional.

## Commit messages

Use the format `type (scope): short description`. The scope is optional.

```text
feat (clipy): add group support to the help formatter
fix (clipy): handle trailing backslash in argv
test: add test for command registration
docs: update installation steps
```

Common types: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`. Write the description in the imperative
mood and keep the first line short.

## Pull request checklist

Before you submit, please check that:

- [ ] the PR targets `develop`
- [ ] the change is focused and explained in the description
- [ ] tests are added or updated, and `uv run pytest` passes
- [ ] documentation is updated if behavior changed
- [ ] commit messages follow the format above

## Review process

I review pull requests in my spare time, so replies can take a while. I may ask for changes, or close a pull
request that doesn't fit the project. Please don't take that personally. Be patient, and be kind.

## Questions

Open an issue with your question: [Q&A](https://github.com/Pipeshell/clipy/discussions/1)

## License

By contributing, you agree that your contributions are licensed under the project's [MIT License](LICENSE).