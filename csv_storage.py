#takes care of the CSV file initialization and the read and write

import csv
import os
import random
import constants
from models import User, Car, MaintenanceRecord


def start_csv():
    #sees if the data directory exists, if not it makes one
    if not os.path.exists(constants.DATA_DIRECTORY):
        os.makedirs(constants.DATA_DIRECTORY)

    #makes the users csv and writes the header if it doesn't exist
    if not os.path.exists(constants.USERS_CSV_PATH):
        with open(constants.USERS_CSV_PATH, 'w', newline='') as f:
            csv_writer = csv.writer(f)
            csv_writer.writerow(constants.USERS_HEADERS)

    #makes the cars csv and writes the header if it doesn't exist
    if not os.path.exists(constants.CARS_CSV_PATH):
        with open(constants.CARS_CSV_PATH, 'w', newline='') as f:
            csv_writer = csv.writer(f)
            csv_writer.writerow(constants.CARS_HEADERS)

    #makes the maintenance records csv and writes the header if it doesn't exist
    if not os.path.exists(constants.RECORDS_CSV_PATH):
        with open(constants.RECORDS_CSV_PATH, 'w', newline='') as f:
            csv_writer = csv.writer(f)
            csv_writer.writerow(constants.RECORDS_HEADERS)


def get_all_users():
    #opens the file and reads it row by row
    users = []
    with open(constants.USERS_CSV_PATH, 'r', newline='') as f:
        csv_reader = csv.reader(f)
        next(csv_reader)  # skips the header row
        for row in csv_reader:
            if len(row) == 4:
                users.append(User(row[0], row[1], row[2], row[3]))
    return users


def add_user(username, password_hash, salt):
    #gives the user a random 6 digit ID and saves it
    user_id = str(random.randint(100000, 999999))
    with open(constants.USERS_CSV_PATH, 'a', newline='') as f:
        csv_writer = csv.writer(f)
        csv_writer.writerow([user_id, username.strip(), password_hash, salt])
    return User(user_id, username.strip(), password_hash, salt)


def get_cars_for_user(user_id):
    #grabs all the cars and filters for that user id
    cars = []
    with open(constants.CARS_CSV_PATH, 'r', newline='') as f:
        csv_reader = csv.reader(f)
        next(csv_reader)
        for row in csv_reader:
            if len(row) == 7 and row[1] == user_id:
                # row goes: car_id, user_id, make, model, year, body_type, current_mileage
                cars.append(Car(row[0], row[1], row[2], row[3], row[4], row[5], row[6]))
    return cars


def add_car(user_id, make, model, year, body_type, current_mileage):
    #writes a new car into the csv file
    car_id = str(random.randint(100000, 999999))
    with open(constants.CARS_CSV_PATH, 'a', newline='') as f:
        csv_writer = csv.writer(f)
        csv_writer.writerow([car_id, user_id, make, model, year, body_type, current_mileage])
    return Car(car_id, user_id, make, model, year, body_type, current_mileage)


def update_car_mileage(car_id, new_mileage):
    #reads all the cars into a list, updates the one wanted, and rewrites the file
    all_rows = []
    with open(constants.CARS_CSV_PATH, 'r', newline='') as f:
        csv_reader = csv.reader(f)
        all_rows.append(next(csv_reader))  # saves the header
        for row in csv_reader:
            if len(row) == 7:
                if row[0] == car_id and int(new_mileage) > int(row[6]):
                    row[6] = str(int(new_mileage))
                all_rows.append(row)

    with open(constants.CARS_CSV_PATH, 'w', newline='') as f:
        csv_writer = csv.writer(f)
        csv_writer.writerows(all_rows)


def delete_car(car_id):
    #removes a car from the cars csv
    kept_cars = []
    with open(constants.CARS_CSV_PATH, 'r', newline='') as f:
        csv_reader = csv.reader(f)
        kept_cars.append(next(csv_reader))
        for row in csv_reader:
            if len(row) == 7 and row[0] != car_id:
                kept_cars.append(row)

    with open(constants.CARS_CSV_PATH, 'w', newline='') as f:
        csv_writer = csv.writer(f)
        csv_writer.writerows(kept_cars)

    #removes all maintenance records for that car
    kept_records = []
    with open(constants.RECORDS_CSV_PATH, 'r', newline='') as f:
        csv_reader = csv.reader(f)
        kept_records.append(next(csv_reader))
        for row in csv_reader:
            if len(row) == 7 and row[1] != car_id:
                kept_records.append(row)

    with open(constants.RECORDS_CSV_PATH, 'w', newline='') as f:
        csv_writer = csv.writer(f)
        csv_writer.writerows(kept_records)


def get_records_for_car(car_id):
    #gets all the maintenance records for one car.
    records = []
    with open(constants.RECORDS_CSV_PATH, 'r', newline='') as f:
        csv_reader = csv.reader(f)
        next(csv_reader)
        for row in csv_reader:
            if len(row) == 7 and row[1] == car_id:
                # row goes: record_id, car_id, service_type, date, mileage, cost, notes
                records.append(MaintenanceRecord(row[0], row[1], row[2], row[3], row[4], row[5], row[6]))
    return records


def add_record(car_id, service_type, date, mileage, cost, notes):
    #saves a mew maintenance record to the csv and it updates the mileage if it higher
    record_id = str(random.randint(100000, 999999))
    with open(constants.RECORDS_CSV_PATH, 'a', newline='') as f:
        csv_writer = csv.writer(f)
        csv_writer.writerow([record_id, car_id, service_type, date, int(mileage), f"{float(cost):.2f}", notes])

    update_car_mileage(car_id, mileage)
    return MaintenanceRecord(record_id, car_id, service_type, date, mileage, cost, notes)


def delete_record(record_id):
    #removes one of the maintenance records from the csv
    kept_records = []
    with open(constants.RECORDS_CSV_PATH, 'r', newline='') as f:
        csv_reader = csv.reader(f)
        kept_records.append(next(csv_reader))
        for row in csv_reader:
            if len(row) == 7 and row[0] != record_id:
                kept_records.append(row)

    with open(constants.RECORDS_CSV_PATH, 'w', newline='') as f:
        csv_writer = csv.writer(f)
        csv_writer.writerows(kept_records)