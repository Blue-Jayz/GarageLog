#the logic for the cars display

import os
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from gui.ui_cars_frame import Ui_CarsFrame
from gui.add_car_dialog import AddCarDialog
import constants
import csv_storage

class CarsFrame(QWidget):
    def __init__(self, user, main_window):
        super().__init__()
        self.user = user
        self.main_window = main_window
        self.cars = []
        self.ui = Ui_CarsFrame()
        self.ui.setupUi(self)

        #connects the buttons and such
        self.ui.addCarButton.clicked.connect(self.add_car)
        self.ui.deleteCarButton.clicked.connect(self.delete_car)
        self.ui.openLogButton.clicked.connect(self.open_log)
        self.ui.carsTable.doubleClicked.connect(self.open_log)

        self.refresh_cars()

    def refresh_cars(self):
        self.cars = csv_storage.get_cars_for_user(self.user.user_id)

        if len(self.cars) == 1:
            self.ui.carCountLabel.setText("1 car")
        else:
            self.ui.carCountLabel.setText(f"{len(self.cars)} cars")

        self.ui.carsTable.setRowCount(len(self.cars))

        for row in range(len(self.cars)):
            car = self.cars[row]

            #loads up the matching car body image
            icon_item = QTableWidgetItem()
            if car.body_type in constants.BODY_TYPE_IMAGES:
                img_name = constants.BODY_TYPE_IMAGES[car.body_type]
            else:
                img_name = "other.png"

            img_path = os.path.join(constants.IMAGES_DIRECTORY, img_name)
            if os.path.exists(img_path):
                icon_item.setIcon(QIcon(img_path))

            self.ui.carsTable.setItem(row, 0, icon_item)
            self.ui.carsTable.setItem(row, 1, QTableWidgetItem(str(car.year)))
            self.ui.carsTable.setItem(row, 2, QTableWidgetItem(car.make))
            self.ui.carsTable.setItem(row, 3, QTableWidgetItem(car.model))
            self.ui.carsTable.setItem(row, 4, QTableWidgetItem(f'{car.current_mileage:,} mi'))
    def add_car(self):
        #opens the add car dialog
        dialog = AddCarDialog(self.user.user_id)
        if dialog.exec():
            self.refresh_cars()

    def delete_car(self):
        #deletes the selected car
        row = self.ui.carsTable.currentRow()
        if row < 0 or row >= len(self.cars):
            QMessageBox.information(self, "No Car Selected", "Please select a car to delete.")
            return
        car = self.cars[row]
        reply = QMessageBox.question(
            self,
            "Delete Car",
            f"Delete {car.year} {car.make} {car.model} and all of its records?"
        )
        if reply == QMessageBox.StandardButton.Yes:
            csv_storage.delete_car(car.car_id)
            self.refresh_cars()

    def open_log(self):
        row = self.ui.carsTable.currentRow()
        if row < 0 or row >= len(self.cars):
            QMessageBox.information(self, "No Car Selected", "Please select a car first.")
            return
        car = self.cars[row]
        self.main_window.show_logs(car)
