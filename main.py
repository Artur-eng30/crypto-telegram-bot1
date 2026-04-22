import asyncio
from app.telegram_sender import send_test_message
from app.news_fetcher import get_news
from app.analyzer import analyze_news
from app.storage import is_seen, mark_seen

CHECK_INTERVAL_SECONDS = 300  # 5 минут


async def run_once():
    news = await get_news()
    print("Найдено новостей:", len(news))

    for item in news:
        title = item["title"]

        if is_seen(title):
            print("Уже отправляли:", title)
            continue

        result = await analyze_news(title)

        # помечаем как просмотренную, даже если сигнала нет
        mark_seen(title)

        if not result:
            print("Сигнала нет:", title)
            continue

        text = (
            f"{result['signal']} | {result['coin']}\n\n"
            f"{title}\n\n"
            f"📊 Confidence: {result['confidence']}\n"
            f"🧠 {result['reason']}\n"
        )

        if "order_type" in result:
            text += (
                f"\n📌 Order: {result['order_type']}\n"
                f"💰 Entry: {result['entry']:.4f}\n"
                f"🛑 SL: {result['stop']:.4f}\n"
                f"🎯 TP1: {result['tp1']:.4f}\n"
                f"🎯 TP2: {result['tp2']:.4f}\n"
            )

        text += f"\n🔗 {item['url']}"

        print("Отправляю:", title)
        await send_test_message(text)
        print("Отправлено")


async def main():
    while True:
        print(f"\n🚀 Новый цикл. Следующая проверка через {CHECK_INTERVAL_SECONDS} сек.")
        try:
            await run_once()
        except Exception as e:
            print("ERROR:", e)

        print(f"⏳ Жду {CHECK_INTERVAL_SECONDS} сек...\n")
        await asyncio.sleep(CHECK_INTERVAL_SECONDS)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")