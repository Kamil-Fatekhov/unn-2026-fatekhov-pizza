from pizza_bot.messenger import Messenger
from pizza_bot.models import CallbackQuery, Message, Order
from pizza_bot.service import OrderService, keyboard, text


class BotHandler:
    def __init__(self, messenger: Messenger, service: OrderService) -> None:
        self._messenger = messenger
        self._service = service

    def _send(self, order: Order) -> None:
        message_id = self._messenger.send_message(
            order.chat_id, text(order), keyboard(order.state)
        )
        self._service.set_message(order, message_id)

    def handle_message(self, message: Message) -> None:
        if message.text == "/start":
            self._send(self._service.start(message.user_id, message.chat_id))

    def handle_callback(self, callback: CallbackQuery) -> None:
        message = callback.message
        if message is not None:
            order = self._service.choose(
                callback.user_id, message.chat_id, message.message_id, callback.data
            )
            if order is not None:
                self._messenger.delete_message(message.chat_id, message.message_id)
                self._send(order)
        self._messenger.answer_callback_query(callback.id)
