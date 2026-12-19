# Security Policy

Thank you for taking the time to look after the security of clipy. It is a small, personally maintained
project, and reports made in good faith are genuinely appreciated.

## Supported versions

clipy is in alpha. Security fixes are provided for **the latest release on the `main` branch** only.
Older versions and the `develop` branch (work in progress) are not covered, so if you are affected, please
update to the latest `main` first.

| Version | Supported |
| --- | --- |
| Latest on `main` | Yes |
| Anything older, and `develop` | No |

## Reporting a vulnerability

Please **do not open a public issue** for a security problem, since that would expose it to everyone before
a fix exists.

Report it privately using GitHub's private vulnerability reporting:

1. Go to the [Security tab](https://github.com/Pipeshell/clipy/security) of this repository.
2. Choose **Report a vulnerability**, or use
   [this direct link](https://github.com/Pipeshell/clipy/security/advisories/new).
3. Describe the problem.

A useful report includes:

- what the problem is and which part of clipy it affects (for example `argv()` or `InteractiveArgumentParser`)
- the steps or a minimal code sample to reproduce it
- the clipy version or commit, your Python version, and your operating system
- the impact you think it has, if you can tell

## What to expect

clipy is maintained in spare time, so I can't promise a fixed schedule. What I can say honestly:

- I read every report and will respond. I aim to reply **within about 7 days**, though it can take longer
  depending on my availability and on how many reports and issues are waiting.
- If the report is valid, I will work on a fix and keep you updated in the private report as things move.
- Once a fix is released, we can agree on when to disclose the details publicly. Credit is given if you
  would like it.

Please give me a reasonable amount of time to respond and fix the problem before you share it publicly.
Thank you for your patience.

## Scope

In scope: vulnerabilities in the code in this repository, such as the command-line tokenizer (`argv()`), the
command registry, and the argument parsing and help formatting.

Out of scope:

- Problems in code you wrote on top of clipy, including the commands you register
- Changes made to a modified copy of the submodule in your own project
- Vulnerabilities in Python itself or in the operating system
- Reports with no demonstrated security impact. These are welcome as regular
  [issues](https://github.com/Pipeshell/clipy/issues) instead.

clipy currently has no third-party runtime dependencies.