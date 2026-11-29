from unittest.mock import Mock

from pizza_bot.dispatcher import Dispatcher
from pizza_bot.models import CallbackQuery, Message, Update


def test_routes_message_to_message_handler():
    handler = Mock()
    message = Message(10, 1, 77, "/start")

    Dispatcher(handler).dispatch(Update(1, message=message))

    handler.handle_message.assert_called_once_with(message)
    handler.handle_callback.assert_not_called()


def test_routes_callback_to_callback_handler():
    handler = Mock()
    callback = CallbackQuery("cb", 77, "margherita", Message(10, 2, 999))

    Dispatcher(handler).dispatch(Update(2, callback_query=callback))

    handler.handle_callback.assert_called_once_with(callback)
    handler.handle_message.assert_not_called()


def test_empty_update_is_ignored():
    handler = Mock()

    Dispatcher(handler).dispatch(Update(3))

    handler.handle_message.assert_not_called()
    handler.handle_callback.assert_not_called()
