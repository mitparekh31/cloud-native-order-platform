
import os
import requests
from flask import Flask, jsonify, request

app = Flask(__name__)

ORDER_SERVICE = os.getenv(
    "ORDER_SERVICE_URL",
    "http://order-service:5001"
)

INVENTORY_SERVICE = os.getenv(
    "INVENTORY_SERVICE_URL",
    "http://inventory-service:5002"
)

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "api-gateway"})

@app.route("/api/orders", methods=["GET", "POST"])
def orders():
    try:
        if request.method == "POST":
            response = requests.post(
                f"{ORDER_SERVICE}/orders",
                json=request.get_json(silent=True) or {},
                timeout=5
            )
        else:
            response = requests.get(
                f"{ORDER_SERVICE}/orders",
                timeout=5
            )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Order service unavailable"}), 503

@app.route("/api/inventory")
def inventory():
    try:
        response = requests.get(
            f"{INVENTORY_SERVICE}/inventory",
            timeout=5
        )
        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Inventory service unavailable"}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

