from unittest.mock import Mock
from urllib.error import URLError

import pytest

from pizza_bot.models import Update
from pizza_bot.polling import LongPolling


def test_first_and_repeated_empty_poll_keep_explicit_zero_offset(messenger):
    dispatcher = Mock()
    polling = LongPolling(messenger, dispatcher, timeout=12)

    polling.run_once()
    polling.run_once()

    assert messenger.polls == [(0, 12), (0, 12)]
    assert polling.offset == 0
    dispatcher.dispatch.assert_not_called()


def test_successful_updates_advance_offset_and_stale_updates_are_skipped(messenger):
    dispatcher = Mock()
    messenger.batches.extend([[Update(5), Update(6)], [Update(6), Update(7)]])
    polling = LongPolling(messenger, dispatcher)

    polling.run_once()
    polling.run_once()

    assert messenger.polls == [(0, 30), (7, 30)]
    assert [call.args[0].update_id for call in dispatcher.dispatch.call_args_list] == [
        5,
        6,
        7,
    ]
    assert polling.offset == 8


def test_failed_dispatch_does_not_acknowledge_failed_update(messenger):
    messenger.batches.append([Update(5), Update(6)])
    dispatcher = Mock()
    dispatcher.dispatch.side_effect = [None, RuntimeError("failure")]
    polling = LongPolling(messenger, dispatcher)

    with pytest.raises(RuntimeError, match="failure"):
        polling.run_once()

    assert polling.offset == 6


def test_network_failure_is_retried_with_pause(messenger):
    messenger.get_updates = Mock(side_effect=[URLError("offline"), KeyboardInterrupt])
    sleep = Mock()
    polling = LongPolling(messenger, Mock())

    with pytest.raises(KeyboardInterrupt):
        polling.run(sleep=sleep)

    assert messenger.get_updates.call_count == 2
    sleep.assert_called_once()
    assert sleep.call_args.args[0] > 0
    assert polling.offset == 0
