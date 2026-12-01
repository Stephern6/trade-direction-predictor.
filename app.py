
import os
import requests
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("TWELVE_DATA_API_KEY")
BASE_URL = "https://api.twelvedata.com"

VALID_INTERVALS = [
    "1min", "5min", "15min", "30min",
    "45min", "1h", "2h", "4h", "8h", "1day"
]


def calculate_atr(values, period=14):
    if len(values) < period + 1:
        return None

    candles = list(reversed(values))
    true_ranges = []

    for i in range(1, len(candles)):
        high = float(candles[i]["high"])
        low = float(candles[i]["low"])
        previous_close = float(candles[i - 1]["close"])

        tr = max(
            high - low,
            abs(high - previous_close),
            abs(low - previous_close)
        )

        true_ranges.append(tr)

    if len(true_ranges) < period:
        return None

    atr = sum(true_ranges[:period]) / period

    for tr in true_ranges[period:]:
        atr = ((atr * (period - 1)) + tr) / period

    return atr


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "api_key_configured": bool(API_KEY)
    })


@app.route("/api/market-data")
def market_data():
    if not API_KEY:
        return jsonify({"error": "API key not configured"}), 503

    symbol = request.args.get("symbol", "EUR/USD").strip()
    interval = request.args.get("interval", "5min").strip()

    if not symbol or len(symbol) > 30:
        return jsonify({"error": "Invalid symbol"}), 400

    if interval not in VALID_INTERVALS:
        return jsonify({"error": "Invalid timeframe"}), 400

    params = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": 100,
        "apikey": API_KEY,
        "format": "JSON"
    }

    try:
        response = requests.get(
            f"{BASE_URL}/time_series",
            params=params,
            timeout=20
        )

        data = response.json()

        if response.status_code != 200 or data.get("status") == "error":
            return jsonify({
                "error": data.get("message", "Market data request failed")
            }), 502

        values = data.get("values", [])

        if not values:
            return jsonify({
                "error": "No market candles returned"
            }), 502

        atr = calculate_atr(values, 14)

        return jsonify({
            "status": "success",
            "symbol": symbol,
            "interval": interval,
            "meta": data.get("meta", {}),
            "values": values,
            "atr": atr,
            "atr_period": 14
        })

    except requests.exceptions.Timeout:
        return jsonify({
            "error": "Market data request timed out"
        }), 504

    except requests.exceptions.RequestException:
        return jsonify({
            "error": "Could not connect to market data provider"
        }), 502

    except (ValueError, KeyError, TypeError):
        return jsonify({
            "error": "Invalid market data response"
        }), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
