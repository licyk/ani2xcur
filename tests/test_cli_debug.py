import logging

from typer.testing import CliRunner

from ani2xcur.cli import app as cli_app


def test_global_debug_option_enables_debug_logging():
    app_logger = logging.getLogger(cli_app.LOGGER_NAME)
    previous_level = app_logger.level
    try:
        result = CliRunner().invoke(cli_app.get_app(), ["--debug", "env"])

        assert result.exit_code == 0, result.exception
        assert app_logger.level == logging.DEBUG
    finally:
        app_logger.setLevel(previous_level)


def test_root_command_debug_option_enables_debug_logging():
    app_logger = logging.getLogger(cli_app.LOGGER_NAME)
    previous_level = app_logger.level
    try:
        result = CliRunner().invoke(cli_app.get_app(), ["env", "--debug"])

        assert result.exit_code == 0, result.exception
        assert app_logger.level == logging.DEBUG
    finally:
        app_logger.setLevel(previous_level)


def test_subcommand_group_debug_option_enables_debug_logging():
    app_logger = logging.getLogger(cli_app.LOGGER_NAME)
    previous_level = app_logger.level
    try:
        result = CliRunner().invoke(cli_app.get_app(), ["convert", "--debug", "win2x", "--help"])

        assert result.exit_code == 0, result.exception
        assert "--debug" in result.output
        assert app_logger.level == logging.DEBUG
    finally:
        app_logger.setLevel(previous_level)


def test_nested_command_debug_option_enables_debug_logging():
    app_logger = logging.getLogger(cli_app.LOGGER_NAME)
    previous_level = app_logger.level
    try:
        result = CliRunner().invoke(cli_app.get_app(), ["cursor", "set", "theme", "--debug", "--help"])

        assert result.exit_code == 0, result.exception
        assert "--debug" in result.output
        assert app_logger.level == logging.DEBUG
    finally:
        app_logger.setLevel(previous_level)


def test_imagemagick_command_is_not_exposed():
    runner = CliRunner()

    help_result = runner.invoke(cli_app.get_app(), ["--help"])
    command_result = runner.invoke(cli_app.get_app(), ["imagemagick"])

    assert help_result.exit_code == 0, help_result.exception
    assert "imagemagick" not in help_result.output.lower()
    assert command_result.exit_code != 0


def test_make_debug_option_supports_legacy_typer_without_type_descriptor(monkeypatch):
    from ani2xcur.cli import cli as cli_module

    captured: dict[str, object] = {}

    class LegacyTyperOption:
        def __init__(self, *, param_decls, is_flag=None, is_eager=False, expose_value=True, help=None, callback=None):
            captured["param_decls"] = param_decls
            captured["is_flag"] = is_flag
            captured["is_eager"] = is_eager
            captured["expose_value"] = expose_value
            captured["help"] = help
            captured["callback"] = callback

    monkeypatch.setattr(cli_module, "TyperOption", LegacyTyperOption)
    option = cli_module._make_debug_option()

    assert isinstance(option, LegacyTyperOption)
    assert captured["param_decls"] == ["--debug"]
    assert captured["is_flag"] is True
