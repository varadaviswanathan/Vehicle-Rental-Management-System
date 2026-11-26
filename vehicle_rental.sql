CREATE DATABASE IF NOT EXISTS vehicle_rental_db;

USE vehicle_rental_db;

CREATE TABLE vehicles(
vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
vehicle_name VARCHAR(50),
vehicle_type VARCHAR(30),
brand VARCHAR(30),
rent_per_day DECIMAL(10,2),
status VARCHAR(20)
);

CREATE TABLE customers(
customer_id INT AUTO_INCREMENT PRIMARY KEY,
customer_name VARCHAR(50),
phone VARCHAR(15),
license_number VARCHAR(30)
);

CREATE TABLE rentals(
rental_id INT AUTO_INCREMENT PRIMARY KEY,
customer_id INT,
vehicle_id INT,
rent_date DATE,
return_date DATE,
total_amount DECIMAL(10,2),
FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
FOREIGN KEY(vehicle_id) REFERENCES vehicles(vehicle_id)
);



SHOW TABLES;
INSERT INTO vehicles (vehicle_name, vehicle_type, brand, rent_per_day, status)
VALUES
('Swift', 'Car', 'Maruti', 1500, 'Available'),
('Activa', 'Bike', 'Honda', 500, 'Available'),
('Creta', 'Car', 'Hyundai', 2500, 'Available'),
('Royal Enfield', 'Bike', 'Royal Enfield', 1200, 'Available');

SELECT * FROM vehicles;

SELECT * FROM customers;

SELECT * FROM rentals;
SELECT * FROM vehicles;