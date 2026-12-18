from clipy import *
import argparse
import sys

class GreetingCommand(Command):
    def __init__(self, name_command, help):
        super().__init__(name_command, help)

    def _build_parser(self):
        args = argparse.ArgumentParser(
            prog=f"clipy {self._name_command}",
            description=self._help
        )
        args.add_argument("--hello", action="store_true", help="Display a greeting message")
        args.add_argument("--name", "-n", type=str, default=None, help="Display a greeting message to -n")
        return args 

    def _run(self, args):
        if args.hello:
            print("Hello from clipy through basic a command line")
        if args.name is not None:
            print(f"Hello from {args.name} through basic a command line")
        return 0

def test_greeting_command_line(capsys):
    command = GreetingCommand("greeting", "A basic command that will give a hello from the system")
    error = command.execute(["-n", "KaAsha"])

    captured = capsys.readouterr()

    assert error == 0
    # assert captured.out == "Hello from clipy through basic a command line\n"
    assert captured.out == "Hello from KaAsha through basic a command line\n"
    assert captured.err == ""
