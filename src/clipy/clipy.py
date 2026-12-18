import argparse
from abc import ABC
from enum import Enum

# ========================================
# ----------    Information     ----------
# ========================================

__version__ = "1.0"
__all__ = [
    "Command",
    "Center",
    "init",
    "argv",
    "HelpFormatter"
]

# ========================================
# ----------    Command Class   ----------
# ========================================
class Command(ABC):
    """
        The Command class is an abstract base class that defines the structure for command-line commands. 
        It provides a framework for building command-line interfaces by requiring subclasses to implement methods 
        for argument parsing and command execution.

        Parameters:
            - `name_command`
            - `help`

        Methods:
            - `__init__(self, name_command: str, help: str):` \n 
                Initializes the command with a name and help description.
            - `_build_parser(self) -> argparse.ArgumentParser:` \n
                Abstract method to build the argument parser for the command. Must be implemented by subclasses.
            - `_run(self, args: argparse.Namespace) -> int:` \n 
                Abstract method to execute the command logic. Must be implemented by subclasses.
            - `execute(self, argv: list[str]) -> int:` \n
                Abstract method to execute the command by parsing the provided arguments and calling the _run method. 
                Returns an integer status code.
    """

    def __init__(self, name_command: str, help: str):
        self._name_command = name_command
        self._help = help

    def _build_parser(self) -> argparse.ArgumentParser:
        """
            Abstract method to build the argument parser for the command. Must be implemented by subclasses.

            Returns:
                An `argparse.ArgumentParser`    
        """
        raise NotImplementedError

    def _run(self, args: argparse.Namespace) -> int:
        """
            Abstract method to execute the command logic. Must be implemented by subclasses.

            Returns:
                The number of errors
        """
        raise NotImplementedError

    def execute(self, argv: list[str]) -> int:
        """
            Abstract method to execute the command by parsing the provided arguments and calling the _run method.

            Returns:
                The number of errors
        """
        parser = self._build_parser()
        args = parser.parse_args(argv)
        return self._run(args)

# ========================================
# ----------    Center Class    ----------
# ========================================
class Center(object):
    """
        The Center class serves as a command center that manages and executes registered commands.

        Parameters:
            - `name_center`
        
        Methods:
            - `__init__(self, name_center: str):` \n
                Initializes the command center with a name and an empty command registry.
            - `register(self, command: Command):` \n
                Registers a command with the command center.
            - `unregistered(self, name_command: str):` \n
                Unregisters a command from the command center by its name.
    """

    def __init__(self, name_center: str):
        self._name_center = name_center
        self._commands = {}

    def __contains__(self, name_command):
        return name_command in self._commands

    def register(self, command: Command) -> bool:
        """
            Registers a command with the command center.

            Returns:
                `bool`
        """
        try:
            self._commands[command._name_command] = command
            return True
        except Exception as ex:
            raise ex

    def unregistered(self, name_command: str):
        """
            Unregisters a command from the command center by its name.

            Returns:
                `bool`
        """
        try:
            self._commands.pop(name_command)
            return True
        except Exception as ex:
            raise ex 

    def get(self, name_command: str) -> Command:
        return self._commands[name_command]

# ========================================================
# ----------    Utility functions and classes   ----------
# ========================================================
class _State(Enum):
    NORMAL = 0
    SINGLE_QUOTATION = 1
    DOUBLE_QUOTATION = 2
    ESCAPE = 3

class _StateMachine(object):
    def __init__(self, current_state: _State):
        self._current_state = current_state

    def check(self, state: _State) -> bool:
        return self._current_state == state

    def change(self, state: _State):
        self._current_state = state

    def get(self) -> _State:
        return self._current_state

def init(name_center: str) -> Center:
    """
        Initializes a command center with the given name.

        Returns:
            An instance of the `Center` class representing the command center.
    """
    return Center(name_center) 

def argv(command_line: str) -> list[str]:
    """
        Parses a command line string into a list of tokens.

        Returns:
            A list of strings representing the parsed tokens from the command line.
    """
    state = _StateMachine(_State.NORMAL)

    tokens = []
    buffer = ""

    for c in command_line:
        if state.check(_State.NORMAL):
            if c == '\'':
                state.change(_State.SINGLE_QUOTATION)
            elif c == '"':
                state.change(_State.DOUBLE_QUOTATION)
            elif c == '\\':
                state.change(_State.ESCAPE)
            elif c == ' ':
                if "=" not in buffer:
                    tokens.append(buffer)
                else:
                    idx_equal = buffer.index("=")
                    tokens.append(buffer[0 : idx_equal]) 
                    tokens.append(buffer[idx_equal + 1 :])
                buffer = ""
            else:
                buffer += c 

        elif state.check(_State.SINGLE_QUOTATION):
            if c == '\'':
                state.change(_State.NORMAL)
            else:
                buffer += c

        elif state.check(_State.DOUBLE_QUOTATION):
            if c == '"':
                state.change(_State.NORMAL)
            else:
                buffer += c

        elif state.check(_State.ESCAPE):
            buffer += c
            state.change(_State.NORMAL)

    if buffer != "":
        tokens.append(buffer)

    return tokens

# ====================================================
# ----------    Helper Formatting Class     ----------
# ====================================================
class HelpFormatter(object):
    pass 
