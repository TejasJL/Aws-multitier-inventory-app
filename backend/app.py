from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql

app = Flask(__name__)
CORS(app)

db_config = {
    "host": "capstone-db.c3ggsw4kekjd.ap-south-1.rds.amazonaws.com",
    "user": "admin",
    "password": "1234Capstone",
    "database": "capstone_db",
    "cursorclass": pymysql.cursors.DictCursor
}

@app.route("/api/health")
def health():
    return jsonify({"status": "Backend is running"})

@app.route("/api/items", methods=["GET"])
def get_items():
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)

@app.route("/api/items", methods=["POST"])
def add_item():
    data = request.json
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO items (name) VALUES (%s)", (data["name"],))
    conn.commit()
    conn.close()
    return jsonify({"message": "Item added"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)