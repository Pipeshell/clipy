import argparse
from abc import ABC
from enum import Enum

# ========================================
# ----------    Information     ----------
# ========================================

__version__ = "0.1.0"
__all__ = [
    "Command",
    "Center",
    "init",
    "argv",
    "HelpFormatter",
    "InteractiveArgumentParser",
    "HelpRequested",
    "ArgumentParserError"
]

# ========================================
# ----------    Utilities       ----------
# ========================================

SYSTEM_GROUP = "system"         # Default group to store commands without any groups

# ========================================
# ----------    Exceptions      ----------
# ========================================

class HelpRequested(Exception):
    pass

class ArgumentParserError(Exception):
    pass

# ========================================
# ----------    Argument Class  ----------
# ========================================

class InteractiveArgumentParser(argparse.ArgumentParser):
    """
        The InteractiveArgumentParser class is a subclass of argparse.ArgumentParser that provides an interactive command-line interface for parsing arguments. 
        It extends the functionality of the standard ArgumentParser by allowing users to input commands interactively and handle errors gracefully.
        Unlike argparse.ArgumentParser, when you call `help` to check a command, it will not exit.

        Methods:
            - `exit(self, status=0, message=None):` \n
                Overrides the exit method to print a message before exiting.
            - `error(self, message):` \n
                Overrides the error method to print usage information and an error message.
    """

    def exit(self, status = 0, message = None):
        if status == 0:
            raise HelpRequested()

        raise ArgumentParserError(message or "Argument parsing failed")

    def error(self, message):
        self.print_usage()
        self._print_message(f"Error: {message}\n")
        raise ArgumentParserError(message)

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
        # parser = self._build_parser()
        # args = parser.parse_args(argv)
        # return self._run(args)

        parser = self._build_parser()

        try:
            args = parser.parse_args(argv)
        except HelpRequested:
            return 0
        except ArgumentParserError:
            return 1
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
        """
            Retrieves a registered command by its name.

            Returns:
                An instance of the `Command` class corresponding to the specified name.
        """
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
    """
        The HelpFormatter class is responsible for formatting and displaying help information for commands registered in a command center. 
        It provides methods to group commands, display usage information, and format descriptions.

        Parameters:
            - `center`
            - `usage`
            - `description`
            - `group`
            - `throw`
        
        Methods:
            - `group_by(self, name_group: str | None = None, item: dict = {}):` \n
                Groups a command under a specified group.
            - `groups(self, name_group: str, *commands: Command):` \n
                Groups multiple commands under a specified group.
            - `show(self, **kwargs):` \n
                Displays the help information, including usage, description, and commands.
    """

    def __init__(self, 
                 center: Center, 
                 usage: str | tuple[str] | None = None, 
                 description: str | list[str] | None = None, 
                 group: bool = False, 
                 throw: bool = False):
        self._center = center
        self._usage = usage
        self._description = description
        self._group = group
        self._throw = throw
        self._dict_help = { SYSTEM_GROUP : {} }

    def _line_height(self, height: int):
        for _ in range(height):
            print()

    def _print_usage(self, left: int, margin_bottom: int):
        print()
        if self._usage is None:
            print("USAGE: [None]")
        if type(self._usage) is tuple:
            print(f"USAGE:{''.ljust(left)}{self._usage[0]}")
            for i in range(1, len(self._usage)):
                print(f"{''.ljust(6 + left)}{self._usage[i]}")
        else:
            print(f"USAGE:{''.ljust(left)}{self._usage}")

        self._line_height(margin_bottom)

    def _print_description(self, left: int, line_height: int, margin_bottom: int):
        if self._description is None:
            print("DESCRIPTIONS: [None]")
        elif type(self._description) is str:
            print(f"DESCRIPTIONS:{self._description.ljust(left)}")
        elif type(self._description) is list:
            print("DESCRIPTIONS:")
            self._line_height(line_height)
            for desc in self._description:
                print(f"{''.ljust(left)}- {desc}")
                self._line_height(line_height)

        self._line_height(margin_bottom)

    def _print_commands(self, left: int, line_height: int, margin_bottom: int):
        print("COMMANDS:")
        self._line_height(line_height)
        if not self._group:
            for name_command, help in self._dict_help.items():
                print(f"{''.ljust(left)}- {name_command}:{''.ljust(left)}{help}")
                self._line_height(line_height) 
        else:
            for group in self._dict_help:
                print(group)
                self._line_height(line_height)
                for name_command, help in self._dict_help[group].items():
                    print(f"{''.ljust(left)}- {name_command}:{''.ljust(left)}{help}")
                    self._line_height(line_height) 

        self._line_height(margin_bottom)

    def _group_by(self, name_group: str | None = None, item: dict = {}):
        if item is None:
            raise TypeError("Item should not be a None")
        
        if name_group is None:
            self._dict_help[SYSTEM_GROUP] |= item 
        else:
            if name_group in self._dict_help:
                self._dict_help[name_group] |= item
            else:
                self._dict_help[name_group] = item 

    def group_by(self, name_group: str, command: Command):
        """
        Groups a command under a specified group.

        Args:
            name_group (str): The name of the group to which the command belongs.
            command (Command): The command to be grouped.
        """
        item = {command._name_command : command._help}

        if not self._group: 
            self._group_by(None, item)
        else:
            # Check if the command exists to create a group
            try:
                self._center.get(command._name_command)
            except KeyError as ke:
                if self._throw:
                    raise ke
                else:
                    print(f"KeyError: The command {command._name_command!r} is unregistered in the center database. "
                        "Hint: try to registe the command before call the command")
                    
            self._group_by(name_group, item)

    def groups(self, name_group: str, *commands: Command):  
        """
            Groups multiple commands under a specified group.

            Args:
                name_group (str): The name of the group to which the commands belong.
                *commands (Command): The commands to be grouped.
        """
        for idx, command in enumerate(commands):
            if not isinstance(command, Command):
                raise TypeError(f"Command at {idx} is not a Command: {type(command)} != Command")
            self.group_by(name_group, command)

    def show(self, **kwargs):
        """
            Displays the help information, including usage, description, and commands.

            Args:
                **kwargs: Optional keyword arguments for formatting the output.
                    - `left (int)`: The number of spaces to indent the output (default: 2).
                    - `margin_bottom (int)`: The number of blank lines to print after each section (default: 1).
                    - `line_height (int)`: The number of blank lines to print between lines of output (default: 1).
        """
        left = kwargs.get("left", 2)
        margin_bottom = kwargs.get("margin_bottom", 1)
        line_height = kwargs.get("line_height", 1)

        self._print_usage(left, margin_bottom)
        self._print_description(left, line_height, margin_bottom)
        self._print_commands(left, line_height, margin_bottom)
