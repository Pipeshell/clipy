<p align="center">
  <img src="assets/logo_clipy_version_1.png" alt="clipy logo" width="480">
</p>

<p align="center">
  <img alt="Python 3.12+" src="https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white">
  <img alt="Built on argparse" src="https://img.shields.io/badge/built%20on-argparse-informational">
  <img alt="Managed with uv" src="https://img.shields.io/badge/managed%20with-uv-DE5FE9">
  <img alt="Tested with pytest" src="https://img.shields.io/badge/tested%20with-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Status: alpha" src="https://img.shields.io/badge/status-alpha-orange">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green">
</p>

<h1 align="center">
    <img src="assets/logo_clipy_version_1.svg" alt="clipy" width="200">   
</h1>

<p align="center">
  A lightweight toolkit for building command-line interfaces quickly, on top of Python's <code>argparse</code>.
</p>

## Overview

clipy is a small toolkit that makes it quick to build a CLI. It keeps `argparse` as the foundation and adds the
pieces that `argparse` leaves to you: a command abstraction, a registry that dispatches by name, a command-line
tokenizer, and a help formatter.

It is designed around one idea: **Python is the interface, and other languages are the backend.** You describe
your commands in Python, and clipy is meant to expose an API that lets a lower-level language do the
performance-critical work underneath. That backend integration is not part of v0.1.0 yet; today the toolkit
covers the Python side.

## Installation

clipy is used as a **git submodule**, kept in a directory of your own project. It has no runtime dependencies
and requires **Python 3.12 or newer**.

1. Add it as a submodule (the `main` branch holds released versions):

   ```bash
   git submodule add -b main https://github.com/Pipeshell/clipy.git libs/clipy
   ```

2. Install it into your project as an editable dependency with [uv](https://docs.astral.sh/uv/):

   ```bash
   uv add --editable ./libs/clipy
   ```

3. Import it:

   ```python
   import clipy
   ```

`libs/clipy` is only an example path; use any directory you like.

### Updating

Updating is up to you, and you can move to a newer version whenever you want:

```bash
git submodule update --remote libs/clipy
```

The `develop` branch holds work in progress. Use `main` unless you want to follow development.

### Customizing

Please do not edit the files inside the submodule. To customize behavior, create your own files in your own
project and build on top of clipy's classes. Changes are not pushed to this repository from a submodule checkout.

## Quick start

clipy is built around a REPL-style prompt: you read a line, turn it into tokens with `clipy.argv()`, and hand
the tokens to the matching command. This is a trimmed version of [`example/basic_cli.py`](example/basic_cli.py):

```python
import argparse
import clipy


class SumCommand(clipy.Command):
    def __init__(self):
        super().__init__("add", "Add two or more numbers")

    def _build_parser(self):
        parser = clipy.InteractiveArgumentParser(
            prog=f"clipy {self._name_command}",
            description=self._help,
        )
        parser.add_argument("nums", type=int, nargs=argparse.ONE_OR_MORE)
        return parser

    def _run(self, args):
        print(sum(args.nums))
        return 0


center = clipy.init("clipy")
center.register(SumCommand())

while True:
    tokens = clipy.argv(input("> "))          # e.g. ["clipy", "add", "1", "2", "3"]
    command = center.get(tokens[1])           # look the command up by name
    command.execute(tokens[2:])               # parse the remaining tokens and run
```

```text
> clipy add 1 2 3
6
```

The full example, including `HelpFormatter` and error handling, is in [`example/basic_cli.py`](example/basic_cli.py).

## Project structure

```text
clipy/
├── src/clipy/     # the library
├── example/       # a runnable basic CLI
├── tests/         # pytest test suite
└── assets/        # logo
```

## Documentation

- Full documentation: [Documentations](docs/USAGE.md)
- Changelog: [Changelog](docs/CHANGELOG.md)

## Contributing, conduct, and security

- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security Policy](SECURITY.md)

## License

Released under the [MIT License](LICENSE).