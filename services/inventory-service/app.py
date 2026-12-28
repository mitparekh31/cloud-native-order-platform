
from flask import Flask, jsonify

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "stock": 20},
    {"id": 2, "name": "Keyboard", "stock": 50},
    {"id": 3, "name": "Mouse", "stock": 100}
]

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "inventory-service"})

@app.route("/inventory")
def get_inventory():
    return jsonify(products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
