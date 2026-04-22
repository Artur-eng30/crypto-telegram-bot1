import httpx


async def get_market_data(symbol="BTCUSDT"):
    url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url, timeout=20.0)
        response.raise_for_status()
        data = response.json()

    return {
        "price": float(data["lastPrice"]),
        "change": float(data["priceChangePercent"]),
    }