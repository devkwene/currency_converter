import requests
import json
import os

API_URL = "https://api.exchangerate-api.com/v4/latest/USD"
OFFLINE_FILE = "offline_rates.json"
HISTORY_FILE = "conversion_history.txt"


def fetch_rates():
    """Fetches live currency rates, saves them offline."""
    try:
        print("\nFetching live rates...")
        response = requests.get(API_URL)
        data = response.json()

        with open(OFFLINE_FILE, "w") as f:
            json.dump(data, f, indent=4)

        print("✔ Live rates loaded.")
        return data["rates"]

    except Exception:
        print("⚠ Could not fetch live rates, using offline rates instead.")
        if os.path.exists(OFFLINE_FILE):
            with open(OFFLINE_FILE, "r") as f:
                data = json.load(f)
                return data["rates"]
        else:
            print("❌ No offline rates available.")
            return None


def save_history(entry):
    with open(HISTORY_FILE, "a") as f:
        f.write(entry + "\n")


def convert_currency(amount, from_currency, to_currency, rates):
    """Convert amount from one currency to another."""
    if from_currency not in rates or to_currency not in rates:
        return None

    usd_amount = amount / rates[from_currency]
    final_amount = usd_amount * rates[to_currency]
    return round(final_amount, 4)


def show_currencies(rates):
    print("\n=== Available Currencies ===")
    count = 0
    for currency in sorted(rates.keys()):
        print(currency, end="  ")
        count += 1
        if count % 10 == 0:
            print()
    print("\n")


def main():
    print("💱 ADVANCED CURRENCY CONVERTER 💱")

    rates = fetch_rates()

    if not rates:
        return

    while True:
        print("\nMenu:")
        print("1. Convert currency")
        print("2. Convert multiple values")
        print("3. Show currency list")
        print("4. Exit")

        choice = input("\nEnter your choice (1–4): ").strip()

        if choice == "1":
            from_cur = input("From currency (e.g. USD): ").upper()
            to_cur = input("To currency (e.g. EUR): ").upper()

            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid number.")
                continue

            result = convert_currency(amount, from_cur, to_cur, rates)

            if result is None:
                print("Invalid currency code.")
            else:
                print(f"\n{amount} {from_cur} = {result} {to_cur}\n")
                save_history(f"{amount} {from_cur} → {result} {to_cur}")

        elif choice == "2":
            from_cur = input("From currency: ").upper()
            to_cur = input("To currency: ").upper()

            values = input("Enter amounts separated by commas (e.g. 10, 45, 100): ")

            try:
                amounts = [float(v.strip()) for v in values.split(",")]
            except ValueError:
                print("Invalid input.")
                continue

            print("\n=== Results ===")
            for amt in amounts:
                res = convert_currency(amt, from_cur, to_cur, rates)
                if res is not None:
                    print(f"{amt} {from_cur} = {res} {to_cur}")
                    save_history(f"{amt} {from_cur} → {res} {to_cur}")

        elif choice == "3":
            show_currencies(rates)

        elif choice == "4":
            print("\nGoodbye!\n")
            break

        else:
            print("\nInvalid choice.\n")


if __name__ == "__main__":
    main()
