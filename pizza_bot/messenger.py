from typing import Protocol

from pizza_bot.models import Update


class Messenger(Protocol):
    def get_updates(self, offset: int, timeout: int) -> list[Update]: ...

    def send_message(
        self, chat_id: int, text: str, reply_markup: dict[str, object] | None = None
    ) -> int: ...

    def delete_message(self, chat_id: int, message_id: int) -> None: ...

    def answer_callback_query(
        self, callback_query_id: str, text: str | None = None
    ) -> None: ...
