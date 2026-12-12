#logic for adding a maintenance record to the csv
from PyQt6.QtCore import QDate
from PyQt6.QtWidgets import QDialog
from gui.ui_add_record_dialog import Ui_Dialog
import constants
import validators
import csv_storage

class AddRecordDialog(QDialog):
    def __init__(self, car):
        super().__init__()
        self.car = car
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        #gets rid of the error text and fills in teh service dropdown menu
        self.ui.errorLabel.setText("")
        for service in constants.SERVICE_TYPES:
            self.ui.serviceTypeComboBox.addItem(service)

        #sets the day to today's and puts teh cars current mileage into teh box
        self.ui.dateEdit.setDate(QDate.currentDate())
        self.ui.mileageLineEdit.setText(str(self.car.current_mileage))

        #connects up the buttons
        self.ui.cancelButton.clicked.connect(self.reject)
        self.ui.saveButton.clicked.connect(self.handle_save)

    def handle_save(self):
        mileage_text = self.ui.mileageLineEdit.text().strip()
        cost_text = self.ui.costLineEdit.text().strip()

        #makes sure the mileages is within bounds using the validator
        if mileage_text == "":
            self.ui.errorLabel.setText("Mileage can't be blank.")
            return

        valid_mileage, error = validators.validate_mileage(mileage_text)
        if not valid_mileage:
            self.ui.errorLabel.setText(error)
            return

        mileage = int(mileage_text)

        #makes sure the cost is valid
        try:
            cost = float(cost_text)
            if cost < 0:
                raise ValueError
        except ValueError:
            self.ui.errorLabel.setText("The cost has to be a positive number.")
            return

        service_type = self.ui.serviceTypeComboBox.currentText()
        date_str = self.ui.dateEdit.date().toString("yyyy-MM-dd")
        notes = self.ui.notesPlainTextEdit.toPlainText().strip()

        csv_storage.add_record(self.car.car_id, service_type, date_str, mileage, cost, notes)

        if mileage > self.car.current_mileage:
            self.car.current_mileage = mileage

        self.accept()