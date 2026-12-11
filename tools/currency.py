
import requests


def convert_currency(amount, from_currency, to_currency):
    """
    Convert an amount from one currency to another.
    """

    try:
        url = (
            f"https://open.er-api.com/v6/latest/"
            f"{from_currency.upper()}"
        )

        response = requests.get(url, timeout=15)

        response.raise_for_status()

        data = response.json()

        if data.get("result") != "success":
            return {"error": "Unable to retrieve exchange rates"}

        rates = data.get("rates", {})

        if to_currency.upper() not in rates:
            return {"error": "Invalid target currency"}

        exchange_rate = rates[to_currency.upper()]

        converted_amount = amount * exchange_rate

        return {
            "from_currency": from_currency.upper(),
            "to_currency": to_currency.upper(),
            "original_amount": amount,
            "exchange_rate": exchange_rate,
            "converted_amount": round(converted_amount, 2)
        }

    except requests.RequestException as e:
        return {"error": f"Currency API error: {str(e)}"}
