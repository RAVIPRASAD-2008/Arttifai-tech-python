# Currency Converter using API
# Internship Project - ARTTIFAI TECH

import requests

def convert_currency(amount, from_currency, to_currency):
    """
    Converts the given amount from one currency to another using exchangerate.host API.
    """
    url = f"https://api.exchangerate.host/convert?from={from_currency}&to={to_currency}&amount={amount}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Check for valid response
        if response.status_code == 200 and data.get("success", True):
            return data["result"]
        else:
            print("❌ Error: Unable to fetch conversion data. Check currency codes.")
            return None
    except Exception as e:
        print("❌ An error occurred:", e)
        return None

def main():
    print("🪙 Currency Converter (Powered by exchangerate.host)\n")
    
    try:
        # Get user input
        amount = float(input("Enter amount: "))
        from_currency = input("Convert from (e.g., USD): ").upper()
        to_currency = input("Convert to (e.g., INR): ").upper()

        # Convert currency
        result = convert_currency(amount, from_currency, to_currency)

        # Display result
        if result is not None:
            print(f"\n✅ Converted Amount: {result:.2f} {to_currency}")
    except ValueError:
        print("❌ Invalid input. Please enter a numeric value for amount.")

if __name__ == "__main__":
    main()
