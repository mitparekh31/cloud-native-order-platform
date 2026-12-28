
from flask import Flask, request, jsonify

app = Flask(__name__)

orders = []
next_id = 1

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "order-service"})

@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)

@app.route("/orders", methods=["POST"])
def create_order():
    global next_id

    data = request.get_json(silent=True) or {}

    if not data.get("product"):
        return jsonify({"error": "Product is required"}), 400

    order = {
        "id": next_id,
        "product": data["product"],
        "quantity": data.get("quantity", 1),
        "status": "created"
    }

    orders.append(order)
    next_id += 1

    return jsonify(order), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

