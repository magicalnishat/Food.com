-- Food Donation Project - MySQL database setup
-- Run this script in MySQL Workbench to create the database and tables.

CREATE DATABASE IF NOT EXISTS food_donations;
USE food_donations;

-- Restaurant table. Add your actual restaurant records to this table when available.
CREATE TABLE IF NOT EXISTS restaurants (
    restaurant_id VARCHAR(30) PRIMARY KEY,
    city VARCHAR(100),
    area VARCHAR(100),
    price_level INT,
    is_active BOOLEAN,
    opening_hour TIME,
    closing_hour TIME,
    average_rating DECIMAL(3,2),
    latitude DECIMAL(10,6),
    longitude DECIMAL(10,6)
);

-- Menu table. restaurant_id is stored as a reference; restaurant rows can be added later.
CREATE TABLE IF NOT EXISTS menu (
    menu_id VARCHAR(30) PRIMARY KEY,
    category VARCHAR(50),
    is_vegetarian BOOLEAN,
    price DECIMAL(10,2),
    restaurant_id VARCHAR(30),
    item_name VARCHAR(150),
    is_available BOOLEAN
);

-- Donation table used by the existing Flask donation form.
CREATE TABLE IF NOT EXISTS form_donations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    donor_name VARCHAR(100) NOT NULL,
    food_name VARCHAR(150) NOT NULL,
    quantity VARCHAR(50) NOT NULL,
    food_type VARCHAR(50) NOT NULL,
    address TEXT NOT NULL,
    expiry VARCHAR(50) NOT NULL,
    description TEXT NOT NULL
);

-- Insert the 34 menu records. INSERT IGNORE avoids duplicate-ID errors if rerun.
INSERT IGNORE INTO menu
(menu_id, category, is_vegetarian, price, restaurant_id, item_name, is_available)
VALUES
('MENU-010028','main',FALSE,280.00,'REST-1002','Masala Dosa',TRUE),
('MENU-010029','main',TRUE,350.00,'REST-1003','Masala Dosa',TRUE),
('MENU-010030','main',TRUE,120.00,'REST-1004','Benne Masala Dosa',TRUE),
('MENU-010031','main',FALSE,450.00,'REST-1005','Chicken Steak',TRUE),
('MENU-010032','main',FALSE,220.00,'REST-1006','Donne Chicken Biryani',TRUE),
('MENU-010033','main',FALSE,320.00,'REST-1007','Andhra Chicken Biryani',TRUE),
('MENU-010034','main',FALSE,280.00,'REST-1008','Meghana Special Chicken Biryani',TRUE),
('MENU-010035','main',FALSE,250.00,'REST-1009','Chicken Kebab',TRUE),
('MENU-010036','main',FALSE,450.00,'REST-1010','Wood Fired Pizza',TRUE),
('MENU-010037','main',TRUE,550.00,'REST-1011','Karnataka Thali',TRUE),
('MENU-010038','main',FALSE,850.00,'REST-1012','Coastal Fish Curry',TRUE),
('MENU-010039','main',FALSE,650.00,'REST-1013','Grilled Steak',TRUE),
('MENU-010040','main',TRUE,750.00,'REST-1014','Vegetable Sushi',TRUE),
('MENU-010041','main',TRUE,950.00,'REST-1015','Margherita Pizza',TRUE),
('MENU-010042','main',FALSE,1100.00,'REST-1016','Thai Green Curry',TRUE),
('MENU-010043','main',FALSE,1200.00,'REST-1017','Chicken Tikka',TRUE),
('MENU-010044','main',TRUE,650.00,'REST-1018','Paneer Butter Masala',TRUE),
('MENU-010045','main',FALSE,450.00,'REST-1019','Chicken Curry',TRUE),
('MENU-010046','main',TRUE,1800.00,'REST-1020','Seasonal Vegetarian Tasting Menu',TRUE),
('MENU-010047','main',TRUE,180.00,'REST-1021','Jolada Rotti Meal',TRUE),
('MENU-010048','main',TRUE,220.00,'REST-1022','Ragi Mudde Meal',TRUE),
('MENU-010049','main',FALSE,380.00,'REST-1023','Kerala Fish Curry',TRUE),
('MENU-010050','main',FALSE,420.00,'REST-1024','Mangalorean Fish Fry',TRUE),
('MENU-010051','main',FALSE,320.00,'REST-1025','Andhra Chicken Meals',TRUE),
('MENU-010052','main',TRUE,350.00,'REST-1026','Kerala Vegetable Stew',TRUE),
('MENU-010053','main',TRUE,420.00,'REST-1027','Burmese Khao Suey',TRUE),
('MENU-010054','main',FALSE,380.00,'REST-1028','Vietnamese Pho',TRUE),
('MENU-010055','main',TRUE,520.00,'REST-1029','Vegetable Ramen',TRUE),
('MENU-010056','main',FALSE,450.00,'REST-1030','Salmon Sushi Roll',TRUE),
('MENU-010057','main',FALSE,350.00,'REST-1031','Naga Pork Curry',TRUE),
('MENU-010058','main',TRUE,320.00,'REST-1032','Thai Vegetable Curry',TRUE),
('MENU-010059','main',FALSE,380.00,'REST-1033','Bengali Fish Curry',TRUE),
('MENU-010060','main',TRUE,280.00,'REST-1034','Kerala Appam and Stew',TRUE),
('MENU-010061','main',TRUE,300.00,'REST-1035','Kerala Vegetable Biryani',TRUE);

-- Verify the setup.
SELECT COUNT(*) AS total_menu_records FROM menu;
SHOW TABLES;
