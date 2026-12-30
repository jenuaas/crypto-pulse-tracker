import time
from api import get_crypto_prices
from database import init_db, save_prices, get_coin_history

COINS = ["bitcoin", "ethereum", "solana", "the-open-network"]

def show_live_prices():
    print("\nFetching live market data...")
    data = get_crypto_prices(COINS)
    if not data:
        return

    save_prices(data)
    print("\n--- LIVE CRYPTO PRICES (Saved to DB) ---")
    for coin in COINS:
        if coin in data:
            price = data[coin]["usd"]
            change = data[coin].get("usd_24h_change", 0)
            arrow = "▲" if change >= 0 else "▼"
            print(f"  {coin.upper():<18} ${price:>10,.2f}   {arrow} {change:+.2f}%")

def show_ascii_chart():
    print("\nAvailable coins:", ", ".join(COINS))
    coin = input("Enter coin name to view chart: ").strip().lower()
    history = get_coin_history(coin, limit=10)

    if not history:
        print("No history found for this coin. Fetch live prices first!")
        return

    prices = [row[1] for row in history]
    min_p, max_p = min(prices), max(prices)
    span = max_p - min_p if max_p != min_p else 1

    print(f"\n--- PRICE HISTORY CHART: {coin.upper()} ---")
    for timestamp, price in history:
        bar_len = int(((price - min_p) / span) * 20) + 1
        bar = "█" * bar_len
        print(f"  {timestamp[11:]} | ${price:>10,.2f} | {bar}")

def set_price_alert():
    print("\nAvailable coins:", ", ".join(COINS))
    coin = input("Which coin to watch? ").strip().lower()
    if coin not in COINS:
        print("Coin not in list.")
        return

    target = float(input(f"Alert when {coin.upper()} reaches ($): "))
    direction = input("Alert when price goes ABOVE or BELOW target? (above/below): ").strip().lower()

    print(f"\nWatching {coin.upper()}... Press Ctrl+C in terminal to stop.")
    try:
        while True:
            data = get_crypto_prices([coin])
            if data and coin in data:
                current = data[coin]["usd"]
                print(f"  Current {coin.upper()}: ${current:,.2f} (Target: ${target:,.2f})")
                if (direction == "above" and current >= target) or (direction == "below" and current <= target):
                    print(f"\n🚨 ALERT! {coin.upper()} hit ${current:,.2f}! \a")
                    break
            time.sleep(15)
    except KeyboardInterrupt:
        print("\nAlert stopped.")

def main():
    init_db()
    while True:
        print("\n===============================")
        print("   CRYPTO PULSE TRACKER v1.0   ")
        print("===============================")
        print("1. Get Live Prices & Save to DB")
        print("2. View Price History Chart")
        print("3. Set Live Price Alert")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ").strip()
        if choice == "1":
            show_live_prices()
        elif choice == "2":
            show_ascii_chart()
        elif choice == "3":
            set_price_alert()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try 1-4.")

if __name__ == "__main__":
    main()
