# shows all the logs

import os
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from gui.ui_logs_frame import Ui_logsFrame
from gui.add_record_dialog import AddRecordDialog
import constants
import csv_storage


def get_record_date(record):
    return record.date


class LogsFrame(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.car = None
        self.records = []
        self.ui = Ui_logsFrame()
        self.ui.setupUi(self)

        #fills up teh filter dropdown
        self.ui.comboBox.addItem("All")
        for service in constants.SERVICE_TYPES:
            self.ui.comboBox.addItem(service)

        #connect up all the buttons and teh filter dropdown menu
        self.ui.backButton.clicked.connect(self.go_back)
        self.ui.comboBox.currentTextChanged.connect(self.refresh_records)
        self.ui.addRecordButton.clicked.connect(self.add_record)
        self.ui.deleteRecordButton.clicked.connect(self.delete_record)

    def load_car(self, car):
        #sets the header info and pics for teh car that was picked
        self.car = car
        self.ui.carTitleLabel.setText(f'{car.year} {car.make} {car.model}')
        self.ui.carMileageLabel.setText(f'Your current mileage: {car.current_mileage:,} mi')

        if car.body_type in constants.BODY_TYPE_IMAGES:
            img_name = constants.BODY_TYPE_IMAGES[car.body_type]
        else:
            img_name = "other.png"

        img_path = os.path.join(constants.IMAGES_DIRECTORY, img_name)
        if os.path.exists(img_path):
            self.ui.carImageLabel.setPixmap(QPixmap(img_path))
        else:
            self.ui.carImageLabel.clear()

        self.ui.comboBox.setCurrentIndex(0)
        self.refresh_records()

    def refresh_records(self):
        if self.car is None:
            return

        all_records = csv_storage.get_records_for_car(self.car.car_id)
        chosen_filter = self.ui.comboBox.currentText()

        #filters to the record by the service type
        self.records = []
        for rec in all_records:
            if chosen_filter == "All" or rec.service_type == chosen_filter:
                self.records.append(rec)

        #sets the newest dates at the top
        self.records.sort(key=get_record_date, reverse=True)

        self.ui.carMileageLabel.setText(f'Your current mileage: {self.car.current_mileage:,} mi')

        #this shows or hides the empty messages
        if len(self.records) == 0:
            self.ui.emptyStateLabel.show()
        else:
            self.ui.emptyStateLabel.hide()

        self.ui.recordsTable.setRowCount(len(self.records))

        for row in range(len(self.records)):
            rec = self.records[row]
            self.ui.recordsTable.setItem(row, 0, QTableWidgetItem(rec.date))
            self.ui.recordsTable.setItem(row, 1, QTableWidgetItem(rec.service_type))
            self.ui.recordsTable.setItem(row, 2, QTableWidgetItem(f"{rec.mileage:,} mi"))
            self.ui.recordsTable.setItem(row, 3, QTableWidgetItem(f"${rec.cost:.2f}"))
            self.ui.recordsTable.setItem(row, 4, QTableWidgetItem(rec.notes))

    def add_record(self):
        if self.car is None:
            return
        dialog = AddRecordDialog(self.car)
        if dialog.exec():
            self.refresh_records()

    def delete_record(self):
        row = self.ui.recordsTable.currentRow()
        if row < 0 or row >= len(self.records):
            QMessageBox.warning(self, "Warning", "Please select a record.")
            return

        rec = self.records[row]
        reply = QMessageBox.question(
            self,
            "Delete",
            f"Are you sure you want to delete {rec.service_type} record from {rec.date}?"
        )
        if reply == QMessageBox.StandardButton.Yes:
            csv_storage.delete_record(rec.record_id)
            self.refresh_records()

    def go_back(self):
        self.main_window.show_cars()