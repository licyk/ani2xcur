import pytest
from typer.testing import CliRunner

from ani2xcur.cli import app as cli_app


@pytest.mark.parametrize(
    ("option", "value"),
    [
        ("--shadow-opacity", "-1"),
        ("--shadow-opacity", "256"),
        ("--xcursor-size", "0"),
    ],
)
def test_win2xcur_rejects_values_outside_option_bounds(option: str, value: str):
    result = CliRunner().invoke(cli_app.get_app(), ["convert", "win2x", option, value, "x"])

    assert result.exit_code == 2, result.output
    assert option in result.output
    assert any(keyword in result.output.lower() for keyword in ("range", "greater than", "less than"))


@pytest.mark.parametrize(
    ("option", "value"),
    [
        ("--shadow-opacity", "0"),
        ("--shadow-opacity", "255"),
        ("--xcursor-size", "1"),
    ],
)
def test_win2xcur_accepts_option_boundary_values(option: str, value: str):
    result = CliRunner().invoke(cli_app.get_app(), ["convert", "win2x", option, value, "--help"])

    assert result.exit_code == 0, result.output
