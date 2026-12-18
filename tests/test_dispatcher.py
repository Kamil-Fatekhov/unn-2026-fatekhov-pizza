from unittest.mock import Mock

from pizza_bot.dispatcher import Dispatcher
from pizza_bot.models import Message, Update


def test_calls_only_first_matching_handler():
    skipped = Mock()
    skipped.can_handle.return_value = False
    selected = Mock()
    selected.can_handle.return_value = True
    later = Mock()
    update = Update(1)

    Dispatcher((skipped, selected, later)).dispatch(update)

    skipped.can_handle.assert_called_once_with(update)
    skipped.handle.assert_not_called()
    selected.handle.assert_called_once_with(update)
    later.can_handle.assert_not_called()
    later.handle.assert_not_called()


def test_ignores_update_if_no_handler_matches():
    handler = Mock()
    handler.can_handle.return_value = False

    Dispatcher((handler,)).dispatch(Update(2))

    handler.handle.assert_not_called()


def test_routes_new_handler_through_registration():
    help_handler = Mock()
    help_handler.can_handle.side_effect = lambda update: (
        update.message is not None and update.message.text == "/help"
    )
    update = Update(3, message=Message(10, 1, 77, "/help"))

    Dispatcher((help_handler,)).dispatch(update)

    help_handler.handle.assert_called_once_with(update)
