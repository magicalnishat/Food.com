
import sqlite3
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Connect to the existing Food.com database
connection = sqlite3.connect(
    os.path.join(BASE_DIR, "food_donations.db")
)

cursor = connection.cursor()

# Create the original donations table
cursor.execute("""
CREATE TABLE IF NOT EXISTS donations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    donor_name TEXT NOT NULL,
    food_name TEXT NOT NULL,
    quantity TEXT NOT NULL,
    pickup_location TEXT NOT NULL,
    contact TEXT NOT NULL,
    pickup_by TEXT NOT NULL
)
""")

# Create the original form donations table
cursor.execute("""
CREATE TABLE IF NOT EXISTS form_donations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    donor_name TEXT NOT NULL,
    food_name TEXT NOT NULL,
    quantity TEXT NOT NULL,
    food_type TEXT NOT NULL,
    address TEXT NOT NULL,
    expiry TEXT NOT NULL,
    description TEXT NOT NULL
)
""")

# Create restaurants table
cursor.execute("""
CREATE TABLE IF NOT EXISTS restaurants (
    _id TEXT PRIMARY KEY,
    price_level INTEGER,
    is_active INTEGER,
    opening_hour TEXT,
    closing_hour TEXT,
    average_rating REAL,
    city TEXT,
    area TEXT,
    latitude REAL,
    longitude REAL,
    name TEXT,
    cuisines TEXT
)
""")

# Create restaurant menu table
cursor.execute("""
CREATE TABLE IF NOT EXISTS restaurant_menu_items (
    _id TEXT PRIMARY KEY,
    category TEXT,
    is_vegetarian INTEGER,
    price REAL,
    restaurant_id TEXT,
    item_name TEXT,
    is_available INTEGER,
    FOREIGN KEY (restaurant_id)
        REFERENCES restaurants(_id)
)
""")

# Read JSON records (array or newline-separated objects)
def read_json_records(filename):
    path = os.path.join(BASE_DIR, filename)

    with open(path, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        return []

    try:
        data = json.loads(content)
        return data if isinstance(data, list) else [data]
    except json.JSONDecodeError:
        return [
            json.loads(line)
            for line in content.splitlines()
            if line.strip()
        ]


# Import Bengaluru restaurants
restaurants = read_json_records("restaurants.json")

for r in restaurants:
    cursor.execute("""
        INSERT INTO restaurants VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(_id) DO UPDATE SET
            price_level=excluded.price_level,
            is_active=excluded.is_active,
            opening_hour=excluded.opening_hour,
            closing_hour=excluded.closing_hour,
            average_rating=excluded.average_rating,
            city=excluded.city,
            area=excluded.area,
            latitude=excluded.latitude,
            longitude=excluded.longitude,
            name=excluded.name,
            cuisines=excluded.cuisines
    """, (
        r["_id"],
        r.get("price_level"),
        int(r.get("is_active", False)),
        r.get("opening_hour"),
        r.get("closing_hour"),
        r.get("average_rating"),
        r.get("city"),
        r.get("area"),
        r.get("latitude"),
        r.get("longitude"),
        r.get("name"),
        json.dumps(r.get("cuisines", []))
    ))

# Import restaurant menu items
menu_items = read_json_records("restaurant_menu_items.json")

for item in menu_items:
    price = item.get("price", 0)

    if isinstance(price, dict):
        price = price.get("$numberDecimal", 0)

    cursor.execute("""
        INSERT INTO restaurant_menu_items VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(_id) DO UPDATE SET
            category=excluded.category,
            is_vegetarian=excluded.is_vegetarian,
            price=excluded.price,
            restaurant_id=excluded.restaurant_id,
            item_name=excluded.item_name,
            is_available=excluded.is_available
    """, (
        item["_id"],
        item.get("category"),
        int(item.get("is_vegetarian", False)),
        float(price),
        item.get("restaurant_id"),
        item.get("item_name"),
        int(item.get("is_available", False))
    ))

# Save changes
connection.commit()

# Display database record counts
restaurant_count = cursor.execute(
    "SELECT COUNT(*) FROM restaurants"
).fetchone()[0]

menu_count = cursor.execute(
    "SELECT COUNT(*) FROM restaurant_menu_items"
).fetchone()[0]

print("Food.com database updated successfully!")
print("Restaurants:", restaurant_count)
print("Menu items:", menu_count)

connection.close()
