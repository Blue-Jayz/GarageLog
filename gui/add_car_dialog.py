#this adds a user's new vehicle into the csv

from PyQt6.QtWidgets import QDialog
from gui.ui_add_car_dialog import Ui_AddCarDialog
import constants
import validators
import csv_storage


class AddCarDialog(QDialog):
    def __init__(self, user_id):
        super().__init__()
        self.user_id = user_id
        self.ui = Ui_AddCarDialog()
        self.ui.setupUi(self)

        #clears up the placeholder error text
        self.ui.errorLabel.setText("")

        #fills the body type dropdown
        for body in constants.BODY_TYPES:
            self.ui.bodyTypeComboBox.addItem(body)

        #fills the make dropdown
        for make in constants.CAR_MAKES_MODELS:
            self.ui.makeComboBox.addItem(make)

        #updates the models whenever a different make is picked
        self.ui.makeComboBox.currentTextChanged.connect(self.update_models)
        self.update_models(self.ui.makeComboBox.currentText())

        #connects up the buttons
        self.ui.cancelButton.clicked.connect(self.reject)
        self.ui.saveButton.clicked.connect(self.handle_save)

    def update_models(self, make):
        #clears the old models and loads the ones for the chosen make
        self.ui.modelComboBox.clear()
        if make in constants.CAR_MAKES_MODELS:
            for model in constants.CAR_MAKES_MODELS[make]:
                self.ui.modelComboBox.addItem(model)
        else:
            self.ui.modelComboBox.addItem("Other")

    def handle_save(self):
        year_text = self.ui.yearLineEdit.text().strip()
        make = self.ui.makeComboBox.currentText().strip()
        model = self.ui.modelComboBox.currentText().strip()
        body_type = self.ui.bodyTypeComboBox.currentText()
        mileage_text = self.ui.mileageLineEdit.text().strip()

        #makes sure the make and model aren't blank
        if make == "" or model == "":
            self.ui.errorLabel.setText("Make and model can't be empty.")
            return

        #makes sure the year is a number and inside the bounds
        try:
            year = int(year_text)
            if year < constants.MIN_YEAR or year > constants.MAX_YEAR:
                self.ui.errorLabel.setText(f"Invalid year: it must be between {constants.MIN_YEAR} and {constants.MAX_YEAR}.")
                return
        except ValueError:
            self.ui.errorLabel.setText("Invalid year: it must be an integer.")
            return

        #makes sure the mileage is good using the validator
        if mileage_text == "":
            self.ui.errorLabel.setText("Mileage can't be empty.")
            return

        valid_mileage, error = validators.validate_mileage(mileage_text)
        if not valid_mileage:
            self.ui.errorLabel.setText(error)
            return

        mileage = int(mileage_text)
        csv_storage.add_car(self.user_id, make, model, year, body_type, mileage)
        self.accept()