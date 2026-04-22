from telegram import Bot
from app.config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, TELEGRAM_CHAT_ID_CHANNEL


async def send_test_message(text: str):
    bot = Bot(token=TELEGRAM_BOT_TOKEN)

    chat_ids = []

    if TELEGRAM_CHAT_ID:
        chat_ids.append(TELEGRAM_CHAT_ID)

    if TELEGRAM_CHAT_ID_CHANNEL:
        chat_ids.append(TELEGRAM_CHAT_ID_CHANNEL)

    for chat_id in chat_ids:
        try:
            if isinstance(chat_id, str) and (chat_id.startswith("-") or chat_id.isdigit()):
                chat_id = int(chat_id)

            await bot.send_message(chat_id=chat_id, text=text)
            print(f"Отправлено в: {chat_id}")
        except Exception as e:
            print(f"Ошибка отправки в {chat_id}: {e}")