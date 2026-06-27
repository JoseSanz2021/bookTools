from typer.testing import CliRunner

from book_tools.cli import app


def test_help_command() -> None:
    runner = CliRunner()

    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "book-tools" in result.output
    assert "Local-first tools" in result.output
