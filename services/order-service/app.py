
import os
import psycopg
from psycopg.rows import dict_row
from flask import Flask, request, jsonify

app = Flask(__name__)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "postgres"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "orderdb"),
    "user": os.getenv("DB_USER", "orderuser"),
    "password": os.environ["DB_PASSWORD"]
}


def get_db_connection():
    return psycopg.connect(**DB_CONFIG, row_factory=dict_row)


def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id SERIAL PRIMARY KEY,
                product VARCHAR(255) NOT NULL,
                quantity INTEGER NOT NULL DEFAULT 1,
                status VARCHAR(50) NOT NULL DEFAULT 'created',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


if os.getenv("SKIP_DB_INIT", "false").lower() != "true":
    init_db()


@app.route("/health")
def health():
    try:
        with get_db_connection() as conn:
            conn.execute("SELECT 1")

        return jsonify({
            "status": "healthy",
            "service": "order-service",
            "database": "connected"
        })

    except psycopg.Error:
        return jsonify({"status": "unhealthy"}), 503


@app.route("/orders", methods=["GET"])
def get_orders():
    try:
        with get_db_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM orders ORDER BY id DESC"
            ).fetchall()

        return jsonify(rows)

    except psycopg.Error:
        return jsonify({"error": "Database error"}), 500


@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json(silent=True) or {}

    product = data.get("product")
    quantity = data.get("quantity", 1)

    if not isinstance(product, str) or not product.strip():
        return jsonify({"error": "Product is required"}), 400

    if type(quantity) is not int or quantity < 1:
        return jsonify({"error": "Quantity must be a positive integer"}), 400

    try:
        with get_db_connection() as conn:
            order = conn.execute(
                """
                INSERT INTO orders (product, quantity)
                VALUES (%s, %s)
                RETURNING *
                """,
                (product.strip(), quantity)
            ).fetchone()

        return jsonify(order), 201

    except psycopg.Error:
        app.logger.exception("Could not create order")
        return jsonify({"error": "Database error"}), 500
