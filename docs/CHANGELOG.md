# Changelog

All notable changes to clipy are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html). While clipy is in alpha (`0.x`), the API
may change between minor versions.

<!--
How to maintain this file:
- Add new changes under [Unreleased] as you work on `develop`.
- When you release, rename [Unreleased] to the version and date, then add a new empty [Unreleased] above it.
- Groups: Added, Changed, Deprecated, Removed, Fixed, Security. Delete groups that have no entries.
- Write for users of the library, not for contributors. Mark breaking changes with **Breaking**.
-->

## [Unreleased]

## [0.1.0] - 2026-12-19

First alpha release.

### Added

- `Command`: base class for a command. Subclasses implement `_build_parser()` and `_run()`, and
  `execute(argv)` handles parsing and returns an exit code (`0` on success, `1` on a parsing error).
- `Center` and `init()`: a registry of commands. `init(name)` creates a `Center`, and a center can
  `register()`, `unregistered()`, and `get()` commands by name, and supports `in`.
- `argv()`: turns a command-line string into a list of tokens. It handles single quotes, double quotes,
  and backslash escapes, and splits `--option=value` into `--option` and `value`.
- `InteractiveArgumentParser`: an `argparse.ArgumentParser` that raises `HelpRequested` or
  `ArgumentParserError` instead of exiting the program, so `--help` and invalid arguments do not end an
  interactive session.
- `HelpRequested` and `ArgumentParserError` exceptions.
- `HelpFormatter`: prints usage, a description, and a list of commands, with optional grouping.
- `example/basic_cli.py`: a runnable REPL-style example with an `add` and a `mutil` command.
- Type information is shipped with the package (`py.typed`).
- Test suite with `pytest`, covering commands, the center, `argv()`, and the help formatter.
- Project files: MIT license, README, and logo.

### Fixed

- Entering `help` (or `--help`) for a command no longer exits the whole program. Pass
  `InteractiveArgumentParser` as the command's parser to get this behavior.

## [0.1.1] - 2026-12-21

### Change

- `HelpFormatter(..., group, ...)`: Change the arg group from `False` into `True`

### Remove

- `USAGE.md`: Remove file `USAGE.md`

[Unreleased]: https://github.com/Pipeshell/clipy/compare/v0.1.0...develop
[0.1.0]: https://github.com/Pipeshell/clipy/releases/tag/v0.1.0
