"""Tests for the command-line interface."""

import pytest

from calculator.cli import main


def run_cli(monkeypatch, answers):
    """Run the calculator, giving it the answers a user would type."""
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt: next(replies))
    return main()


@pytest.mark.parametrize(
    "symbol, expected",
    [
        ("+", "6.0 + 2.0 = 8.0"),
        ("-", "6.0 - 2.0 = 4.0"),
        ("*", "6.0 * 2.0 = 12.0"),
        ("/", "6.0 / 2.0 = 3.0"),
    ],
)
def test_prints_result(monkeypatch, capsys, symbol, expected):
    assert run_cli(monkeypatch, ["6", symbol, "2"]) == 0
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.parametrize(
    "answers, message",
    [
        (["abc"], "Invalid input"),
        (["6", "+", "abc"], "Invalid input"),
        (["6", "%", "2"], "Unknown operation"),
        (["6", "/", "0"], "Cannot divide by zero"),
    ],
)
def test_reports_invalid_input(monkeypatch, capsys, answers, message):
    assert run_cli(monkeypatch, answers) == 1
    assert message in capsys.readouterr().out
