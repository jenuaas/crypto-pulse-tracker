import requests

URL = "https://api." + "coingecko.com" + "/api/v3/simple/price"


def get_crypto_prices(coins=None):
    if coins is None:
        coins = ["bitcoin", "ethereum", "solana", "the-open-network"]
    
    params = {
        "ids": ",".join(coins),
        "vs_currencies": "usd",
        "include_24hr_change": "true"
    }
    headers = {"User-Agent": "CryptoPulseTracker/1.0"}
    
    try:
        response = requests.get(URL, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"Network error: {error}")
        return None

if __name__ == "__main__":
    data = get_crypto_prices()
    if data:
        for coin, info in data.items():
            price = info["usd"]
            change = info["usd_24h_change"]
            print(f"{coin.upper()}: ${price:,.2f} ({change:+.2f}%)")
