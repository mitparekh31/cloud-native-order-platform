
import os
import requests
import redis
import json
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

cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True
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
        cached_data = cache.get("inventory")

        if cached_data:
            return jsonify({
                "source": "redis-cache",
                "data": json.loads(cached_data)
            })

        response = requests.get(
            f"{INVENTORY_SERVICE}/inventory",
            timeout=5
        )
        response.raise_for_status()

        inventory_data = response.json()

        cache.setex(
            "inventory",
            60,
            json.dumps(inventory_data)
        )

        return jsonify({
            "source": "inventory-service",
            "data": inventory_data
        })

    except (requests.RequestException, redis.RedisError):
        app.logger.exception("Inventory request or cache failed")
        return jsonify({"error": "Inventory service or cache unavailable"}), 503
