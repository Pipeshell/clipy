from clipy import *

# ==================
# Workspace Commands
# ==================

class InitCommand(Command):
    def __init__(self):
        super().__init__(
            "init",
            "Initialize a new workspace with the required configuration files, project structure, and development environment."
        )


class GraphCommand(Command):
    def __init__(self):
        super().__init__(
            "graph",
            "Generate and visualize the dependency graph of projects and packages within the current workspace."
        )


class ShowCommand(Command):
    def __init__(self):
        super().__init__(
            "show",
            "Display detailed information about a project, including its configuration, dependencies, targets, and available tasks."
        )


# =================
# Generate Commands
# =================

class GenerateCommand(Command):
    def __init__(self):
        super().__init__(
            "generate",
            "Generate new projects, libraries, components, modules, and other resources using the selected generator."
        )


class GenerateAliasCommand(Command):
    def __init__(self):
        super().__init__(
            "g",
            "Alias for the generate command. Quickly generate projects, libraries, components, and other workspace resources."
        )


# ================
# Project Commands
# ================

class BuildCommand(Command):
    def __init__(self):
        super().__init__(
            "build",
            "Build the specified project and generate production-ready artifacts with the configured build executor."
        )


class TestCommand(Command):
    def __init__(self):
        super().__init__(
            "test",
            "Execute unit tests and integration tests for the specified project with configurable test runners and coverage reports."
        )


class ServeCommand(Command):
    def __init__(self):
        super().__init__(
            "serve",
            "Start a local development server with automatic rebuilding and live reload whenever source files are modified."
        )


class LintCommand(Command):
    def __init__(self):
        super().__init__(
            "lint",
            "Analyze source code to detect potential errors, coding standard violations, and maintainability issues."
        )


class RunCommand(Command):
    def __init__(self):
        super().__init__(
            "run",
            "Execute a specific target defined in the project configuration, with optional parameters and dependency resolution."
        )


# ====================
# Maintenance Commands
# ====================

class ResetCommand(Command):
    def __init__(self):
        super().__init__(
            "reset",
            "Reset the workspace state and clear cached metadata to resolve potential inconsistencies in the project environment."
        )


class RepairCommand(Command):
    def __init__(self):
        super().__init__(
            "repair",
            "Inspect and repair workspace configuration files, resolve structural inconsistencies, and restore missing metadata."
        )


class ReportCommand(Command):
    def __init__(self):
        super().__init__(
            "report",
            "Generate a diagnostic report containing workspace information, project configurations, dependency status, and environment details."
        )

# =============================
# Group by commands into groups
# =============================

workspace_commands = [
    InitCommand(),
    GraphCommand(),
    ShowCommand()
]

generate_commands = [
    GenerateCommand(),
    GenerateAliasCommand()
]

project_commands = [
    BuildCommand(),
    TestCommand(),
    ServeCommand(),
    LintCommand(),
    RunCommand()
]

maintenance_commands = [
    ResetCommand(),
    RepairCommand(),
    ReportCommand()
]

all_commands = (
    workspace_commands
    + generate_commands
    + project_commands
    + maintenance_commands
)

# ==============
# Help formatter
# ==============

center = init("clipy")

for command in all_commands:
    center.register(command)

formatter = HelpFormatter(
    center=center,
    usage="nx <command> [options]",
    description=[
        "Nx is a smart, extensible build system.",
        "It provides tools for managing monorepos, projects, dependencies, and development workflows."
    ],
    group=True
)

formatter.groups("Workspace", *workspace_commands)
formatter.groups("Generate", *generate_commands)
formatter.groups("Project", *project_commands)
formatter.groups("Maintenance", *maintenance_commands)

def test_help_formatter():
    formatter.show(
        left=4,
        margin_bottom=1,
        line_height=1
    )
