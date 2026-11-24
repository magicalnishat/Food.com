
import sqlite3

# Connect to the Food.com database
connection = sqlite3.connect("food_donations.db")

# Create a cursor
cursor = connection.cursor()

# Create the donations table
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
# Create a table matching the current donation form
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
# Save changes
connection.commit()

# Close the connection
connection.close()

print("Food.com database created successfully!")
