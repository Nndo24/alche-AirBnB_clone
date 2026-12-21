-- prepares a MySQL server for the project: hbnb_dev_db database and hbnb_dev user
-- create the database if it doesn't exist
CREATE DATABASE IF NOT EXISTS hbnb_dev_db;
-- create the user if it doesn't exist
CREATE USER IF NOT EXISTS 'hbnb_dev'@'localhost' IDENTIFIED BY 'hbnb_dev_pwd';
-- give hbnb_dev all privileges on hbnb_dev_db only
GRANT ALL PRIVILEGES ON `hbnb_dev_db`.* TO 'hbnb_dev'@'localhost';
-- give hbnb_dev SELECT on performance_schema only
GRANT SELECT ON `performance_schema`.* TO 'hbnb_dev'@'localhost';
FLUSH PRIVILEGES;
