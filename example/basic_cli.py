import argparse
import clipy

class SumCommand(clipy.Command):
    def __init__(self):
        super().__init__(
            "add",
            "Add two or more numbers"
        )

    def _build_parser(self):
        parser = clipy.InteractiveArgumentParser(
            prog=f"clipy {self._name_command}",
            description=self._help
        )
        parser.add_argument("nums", type=int, nargs=argparse.ONE_OR_MORE)
        return parser

    def _run(self, args):
        if args is None:
            return -1
        print(sum(args.nums))
        return 0

class MutilCommand(clipy.Command):
    def __init__(self):
        super().__init__(
            "mutil",
            "Mutil two or more numbers"
        )

    def _build_parser(self):
        parser = argparse.ArgumentParser(
            prog=f"clipy {self._name_command}",
            description=self._help
        )
        parser.add_argument("nums", type=int, nargs=argparse.ONE_OR_MORE)
        return parser

    def _run(self, args):
        if args is None:
            return -1
        result = 1
        for n in args.nums:
            result *= n
        print(result)
        return 0

center = clipy.init("clipy")

center.register(SumCommand())
center.register(MutilCommand())

help_formatter = clipy.HelpFormatter(
    center,
    usage="clipy <command> [arguments]",
    description="A lightweight and extensible command-line project manager.",
    group=True
)
help_formatter.groups(None, SumCommand(), MutilCommand())
help_string = ["help", "--help", "-h", "?"]

while True:
    command = str(input("> "))
    argv = clipy.argv(command)

    if argv[0] != center._name_center:
        print(f"Error: unknown command {argv[0]}")
        continue

    if len(argv) <= 1:
        print(f"Error: No command to execute")
        continue

    if argv[1] in help_string:
        help_formatter.show()
        continue

    try:
        command = center.get(argv[1])
    except KeyError:
        print(f"Error: unknow command {argv[1]}")
        continue

    command.execute(argv[2:])
    continue
