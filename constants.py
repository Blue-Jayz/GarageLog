# All the constants for the application

import os

#The Directory and file paths
DATA_DIRECTORY = "data"
USERS_CSV_Path = os.path.join(DATA_DIRECTORY, "users.csv")
CARS_CSV_PATH = os.path.join(DATA_DIRECTORY, "cars.csv")
RECORDS_CSV_Path = os.path.join(DATA_DIRECTORY, "maintenance_records.csv")

#Headers for the CSV files
USERS_HEADERS = ["user_id", "username", "password_hash", "salt"]
CARS_HEADERS = ["car_id", "user_id", "make", "model", "year", "current_mileage"]
RECORDS_HEADERS = ["record_id", "car_id", "service_type", "date", "mileage", "cost", "notes"]

#Some formatting
DATE_FORMAT = "%Y-%m-%d"

#Dropdown menu values
SERVICE_TYPES = [
    "Oil Change",
    "Tire Rotation",
    "Brakes",
    "Battery Replacement",
    "transmission Service",
    "Inspection",
    "Other"
]

#Limits for validators
MIN_USERNAME_LENGTH = 3
MAX_USERNAME_LENGTH = 20
MIN_PASSWORD_LENGTH = 10
MIN_YEAR = 1886
MAX_YEAR = 2100
MAX_MILEAGE = 2000000