from typing import Protocol

from pizza_bot.models import CallbackQuery, Message, Update


class Handler(Protocol):
    def handle_message(self, message: Message) -> None: ...

    def handle_callback(self, callback: CallbackQuery) -> None: ...


class Dispatcher:
    def __init__(self, handler: Handler) -> None:
        self._handler = handler

    def dispatch(self, update: Update) -> None:
        if update.message is not None:
            self._handler.handle_message(update.message)
        elif update.callback_query is not None:
            self._handler.handle_callback(update.callback_query)
