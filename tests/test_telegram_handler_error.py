import logging

import pytest
from telegram.error import BadRequest, Forbidden, TimedOut

from my_planner.bot.telegram_io import log_handler_error


def _levels(caplog):
    return [r.levelno for r in caplog.records if r.msg == "telegram_handler_error"]


def test_transient_telegram_error_is_warning(caplog):
    with caplog.at_level(logging.DEBUG):
        log_handler_error(TimedOut("Timed out"))
    assert _levels(caplog) == [logging.WARNING]


@pytest.mark.parametrize("err", [BadRequest("x"), Forbidden("x"), ValueError("x")])
def test_other_errors_stay_error(caplog, err):
    with caplog.at_level(logging.DEBUG):
        log_handler_error(err)
    assert _levels(caplog) == [logging.ERROR]
