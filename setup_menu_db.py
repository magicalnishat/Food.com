
import sqlite3

# Connect to the existing project database
conn = sqlite3.connect("food_donations.db")
cursor = conn.cursor()

# Create restaurants table
cursor.execute("""
CREATE TABLE IF NOT EXISTS restaurants (
    restaurant_id TEXT PRIMARY KEY,
    city TEXT,
    area TEXT,
    price_level INTEGER,
    is_active BOOLEAN,
    opening_hour TEXT,
    closing_hour TEXT,
    average_rating REAL,
    latitude REAL,
    longitude REAL
)
""")

# Create menu table
cursor.execute("""
CREATE TABLE IF NOT EXISTS menu (
    menu_id TEXT PRIMARY KEY,
    category TEXT,
    is_vegetarian BOOLEAN,
    price REAL,
    restaurant_id TEXT,
    item_name TEXT,
    is_available BOOLEAN
)
""")

# Menu records
menu_data = [
("MENU-010028","main",0,280,"REST-1002","Masala Dosa",1),
("MENU-010029","main",1,350,"REST-1003","Masala Dosa",1),
("MENU-010030","main",1,120,"REST-1004","Benne Masala Dosa",1),
("MENU-010031","main",0,450,"REST-1005","Chicken Steak",1),
("MENU-010032","main",0,220,"REST-1006","Donne Chicken Biryani",1),
("MENU-010033","main",0,320,"REST-1007","Andhra Chicken Biryani",1),
("MENU-010034","main",0,280,"REST-1008","Meghana Special Chicken Biryani",1),
("MENU-010035","main",0,250,"REST-1009","Chicken Kebab",1),
("MENU-010036","main",0,450,"REST-1010","Wood Fired Pizza",1),
("MENU-010037","main",1,550,"REST-1011","Karnataka Thali",1),
("MENU-010038","main",0,850,"REST-1012","Coastal Fish Curry",1),
("MENU-010039","main",0,650,"REST-1013","Grilled Steak",1),
("MENU-010040","main",1,750,"REST-1014","Vegetable Sushi",1),
("MENU-010041","main",1,950,"REST-1015","Margherita Pizza",1),
("MENU-010042","main",0,1100,"REST-1016","Thai Green Curry",1),
("MENU-010043","main",0,1200,"REST-1017","Chicken Tikka",1),
("MENU-010044","main",1,650,"REST-1018","Paneer Butter Masala",1),
("MENU-010045","main",0,450,"REST-1019","Chicken Curry",1),
("MENU-010046","main",1,1800,"REST-1020","Seasonal Vegetarian Tasting Menu",1),
("MENU-010047","main",1,180,"REST-1021","Jolada Rotti Meal",1),
("MENU-010048","main",1,220,"REST-1022","Ragi Mudde Meal",1),
("MENU-010049","main",0,380,"REST-1023","Kerala Fish Curry",1),
("MENU-010050","main",0,420,"REST-1024","Mangalorean Fish Fry",1),
("MENU-010051","main",0,320,"REST-1025","Andhra Chicken Meals",1),
("MENU-010052","main",1,350,"REST-1026","Kerala Vegetable Stew",1),
("MENU-010053","main",1,420,"REST-1027","Burmese Khao Suey",1),
("MENU-010054","main",0,380,"REST-1028","Vietnamese Pho",1),
("MENU-010055","main",1,520,"REST-1029","Vegetable Ramen",1),
("MENU-010056","main",0,450,"REST-1030","Salmon Sushi Roll",1),
("MENU-010057","main",0,350,"REST-1031","Naga Pork Curry",1),
("MENU-010058","main",1,320,"REST-1032","Thai Vegetable Curry",1),
("MENU-010059","main",0,380,"REST-1033","Bengali Fish Curry",1),
("MENU-010060","main",1,280,"REST-1034","Kerala Appam and Stew",1),
("MENU-010061","main",1,300,"REST-1035","Kerala Vegetable Biryani",1)
]

# Insert records without duplicates
cursor.executemany("""
INSERT OR IGNORE INTO menu
(menu_id, category, is_vegetarian, price,
 restaurant_id, item_name, is_available)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", menu_data)

conn.commit()

# Display total records
cursor.execute("SELECT COUNT(*) FROM menu")
print("Total menu records:", cursor.fetchone()[0])

# Display first five records
cursor.execute("SELECT * FROM menu LIMIT 5")
for row in cursor.fetchall():
    print(row)

conn.close()

print("Database setup completed successfully!")
