-- prepares a MySQL server for the project: hbnb_test_db database and hbnb_test user
-- create the database if it doesn't exist
CREATE DATABASE IF NOT EXISTS hbnb_test_db;
-- create the user if it doesn't exist
CREATE USER IF NOT EXISTS 'hbnb_test'@'localhost' IDENTIFIED BY 'hbnb_test_pwd';
-- give hbnb_test all privileges on hbnb_test_db only
GRANT ALL PRIVILEGES ON `hbnb_test_db`.* TO 'hbnb_test'@'localhost';
-- give hbnb_test SELECT on performance_schema only
GRANT SELECT ON `performance_schema`.* TO 'hbnb_test'@'localhost';
FLUSH PRIVILEGES;
