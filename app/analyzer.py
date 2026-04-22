from app.market_data import get_market_data


POSITIVE_WORDS = [
    "listing", "launch", "etf", "partnership", "adoption",
    "approval", "approved", "integration", "mainnet", "futures",
    "expansion", "perpetual", "perps"
]

NEGATIVE_WORDS = [
    "hack", "exploit", "ban", "lawsuit", "delist",
    "fraud", "attack", "breach", "investigation"
]

IGNORE_NEWS_PHRASES = [
    "what happened in crypto today",
    "crypto today",
    "market update",
    "daily recap",
    "weekly recap",
    "roundup",
    "round up",
    "news update",
    "top stories",
]


def detect_coin_and_symbol(title: str):
    text = title.lower()

    if "bitcoin" in text or "btc" in text:
        return "BTC", "BTCUSDT"
    if "ethereum" in text or "eth" in text:
        return "ETH", "ETHUSDT"
    if "solana" in text or "sol" in text:
        return "SOL", "SOLUSDT"
    if "ripple" in text or "xrp" in text:
        return "XRP", "XRPUSDT"
    if "dogecoin" in text or "doge" in text:
        return "DOGE", "DOGEUSDT"
    if "bnb" in text or "binance coin" in text:
        return "BNB", "BNBUSDT"
    if "ton" in text or "toncoin" in text:
        return "TON", "TONUSDT"

    return None, None


async def analyze_news(title: str):
    text = title.lower().strip()

    if any(phrase in text for phrase in IGNORE_NEWS_PHRASES):
        return None

    coin, symbol = detect_coin_and_symbol(title)

    has_positive = any(word in text for word in POSITIVE_WORDS)
    has_negative = any(word in text for word in NEGATIVE_WORDS)

    if not has_positive and not has_negative:
        return None

    # Если конкретной монеты нет — торгуем реакцию рынка через BTC
    if not coin or not symbol:
        market = await get_market_data("BTCUSDT")
        price = market["price"]
        change = market["change"]

        if has_positive:
            entry = price * 0.995
            stop = entry * 0.985
            tp1 = entry * 1.020
            tp2 = entry * 1.035

            return {
                "signal": "🟡 BTC SETUP LONG",
                "coin": "BTC",
                "order_type": "LIMIT",
                "entry": entry,
                "stop": stop,
                "tp1": tp1,
                "tp2": tp2,
                "confidence": "60%",
                "reason": f"общая позитивная новость → возможен рост рынка ({change:.2f}%)"
            }

        if has_negative:
            entry = price * 1.005
            stop = entry * 1.015
            tp1 = entry * 0.980
            tp2 = entry * 0.965

            return {
                "signal": "🟡 BTC SETUP SHORT",
                "coin": "BTC",
                "order_type": "LIMIT",
                "entry": entry,
                "stop": stop,
                "tp1": tp1,
                "tp2": tp2,
                "confidence": "60%",
                "reason": f"общая негативная новость → возможен дамп рынка ({change:.2f}%)"
            }

        return None

    market = await get_market_data(symbol)
    price = market["price"]
    change = market["change"]

    # Позитивная новость
    if has_positive:
        if change >= 0.8:
            entry = price
            stop = entry * 0.985
            tp1 = entry * 1.020
            tp2 = entry * 1.040

            return {
                "signal": "🟢 CONFIRMED LONG",
                "coin": coin,
                "order_type": "MARKET",
                "entry": entry,
                "stop": stop,
                "tp1": tp1,
                "tp2": tp2,
                "confidence": "78%",
                "reason": f"позитивная новость + рынок подтверждает ({change:.2f}%)"
            }

        entry = price * 0.995
        stop = entry * 0.985
        tp1 = entry * 1.020
        tp2 = entry * 1.035

        return {
            "signal": "🟡 SETUP LONG",
            "coin": coin,
            "order_type": "LIMIT",
            "entry": entry,
            "stop": stop,
            "tp1": tp1,
            "tp2": tp2,
            "confidence": "64%",
            "reason": f"позитивная новость, но подтверждения ещё нет ({change:.2f}%)"
        }

    # Негативная новость
    if has_negative:
        if change <= -0.8:
            entry = price
            stop = entry * 1.015
            tp1 = entry * 0.980
            tp2 = entry * 0.960

            return {
                "signal": "🔴 CONFIRMED SHORT",
                "coin": coin,
                "order_type": "MARKET",
                "entry": entry,
                "stop": stop,
                "tp1": tp1,
                "tp2": tp2,
                "confidence": "78%",
                "reason": f"негативная новость + рынок подтверждает ({change:.2f}%)"
            }

        entry = price * 1.005
        stop = entry * 1.015
        tp1 = entry * 0.980
        tp2 = entry * 0.965

        return {
            "signal": "🟡 SETUP SHORT",
            "coin": coin,
            "order_type": "LIMIT",
            "entry": entry,
            "stop": stop,
            "tp1": tp1,
            "tp2": tp2,
            "confidence": "64%",
            "reason": f"негативная новость, но подтверждения ещё нет ({change:.2f}%)"
        }

    return None