#All the data model variable assignments in this program

class User:
    #represents the registered user in the program
    def __init__(self, user_id, username, password_hash, salt):
        self.user_id = user_id
        self.username = username
        self.password_hash = password_hash
        self.salt = salt
class Car:
    #represents the vehicle that belongs to each specific user
    def __init__(self, car_id, user_id, make, model, year, body_type, current_mileage):
        self.car_id = car_id
        self.user_id = user_id
        self.make = make
        self.model = model
        self.year = int(year)
        self.body_type = body_type
        self.current_mileage = int(current_mileage)

class MaintenanceRecord:
    #represents a maintenance logged for a specific car.
    def __init__(self, record_id, car_id, service_type, date, mileage, cost, notes):
        self.record_id = record_id
        self.car_id = car_id
        self.service_type = service_type
        self.date = date
        self.mileage = int(mileage)
        self.cost = float(cost)
        self.notes = notes
