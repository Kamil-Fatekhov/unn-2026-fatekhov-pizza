from collections.abc import Iterable
from typing import Protocol

from pizza_bot.models import Update


class Handler(Protocol):
    def can_handle(self, update: Update) -> bool: ...

    def handle(self, update: Update) -> None: ...


class Dispatcher:
    def __init__(self, handlers: Iterable[Handler]) -> None:
        self._handlers = tuple(handlers)

    def dispatch(self, update: Update) -> None:
        for handler in self._handlers:
            if handler.can_handle(update):
                handler.handle(update)
                return
