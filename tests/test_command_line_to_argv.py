from clipy import *

def test_cli_to_argv():
    command_line_string = "clipy basic-command --option1 -v 123 --abc=456 'Hello world'"
    result = argv(command_line_string)
    assert result == ["clipy", "basic-command", "--option1", "-v", "123", "--abc", "456", "Hello world"]
