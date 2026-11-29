import logging

from pizza_bot.config import Config
from pizza_bot.dispatcher import Dispatcher
from pizza_bot.errors import TelegramApiError
from pizza_bot.handlers import BotHandler
from pizza_bot.polling import LongPolling
from pizza_bot.service import OrderService
from pizza_bot.sqlite_storage import SQLiteStorage
from pizza_bot.telegram import TelegramMessenger


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    try:
        config = Config.from_env()
    except ValueError as error:
        raise SystemExit(str(error)) from None
    storage = SQLiteStorage(config.db_path)
    try:
        messenger = TelegramMessenger(config.token, config.base_url)
        handler = BotHandler(messenger, OrderService(storage))
        LongPolling(messenger, Dispatcher(handler)).run()
    except KeyboardInterrupt:
        logging.info("Bot stopped")
    except TelegramApiError as error:
        raise SystemExit(str(error)) from None
    finally:
        storage.close()


if __name__ == "__main__":
    main()
