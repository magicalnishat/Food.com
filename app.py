from flask import Flask, request, jsonify, send_from_directory
import sqlite3

app = Flask(__name__, static_folder="static")


# Connect to the Food.com database
def get_db_connection():
    connection = sqlite3.connect("food_donations.db")
    connection.row_factory = sqlite3.Row
    return connection


# Open the Food.com homepage
@app.route("/")
def home():
    return send_from_directory("static", "index.html")


# Save a new food donation
@app.route("/api/donations", methods=["POST"])
def add_donation():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid donation data"}), 400

    required_fields = [
        "donorName",
        "foodName",
        "quantity",
        "foodType",
        "address",
        "expiry",
        "description"
    ]

    for field in required_fields:
        value = data.get(field)

        if not isinstance(value, str) or not value.strip():
            return jsonify({"error": field + " is required"}), 400

    connection = get_db_connection()

    connection.execute("""
        INSERT INTO form_donations
        (donor_name, food_name, quantity, food_type,
         address, expiry, description)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["donorName"].strip(),
        data["foodName"].strip(),
        data["quantity"].strip(),
        data["foodType"].strip(),
        data["address"].strip(),
        data["expiry"].strip(),
        data["description"].strip()
    ))

    connection.commit()
    connection.close()

    return jsonify({"message": "Donation saved successfully!"}), 201


# Get all food donations
@app.route("/api/donations", methods=["GET"])
def get_donations():
    connection = get_db_connection()

    donations = connection.execute("""
        SELECT
            id,
            donor_name AS donorName,
            food_name AS foodName,
            quantity,
            food_type AS foodType,
            address,
            expiry,
            description
        FROM form_donations
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return jsonify([dict(donation) for donation in donations])


if __name__ == "__main__":
    app.run(debug=True)