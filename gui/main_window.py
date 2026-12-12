#The main dashboard that has the Cars and logs

from PyQt6.QtWidgets import QDialog
from gui.ui_main_window import Ui_mainWindow
from gui.cars_frame import CarsFrame
from gui.logs_frame import LogsFrame

class MainWindow(QDialog):

    def __init__(self, user):
        #starts this dashboard for the logged in user
        super().__init__()
        self.user = user
        self.ui = Ui_mainWindow()
        self.ui.setupUi(self)

        self.ui.welcomeLabel.setText(f"Welcome, {self.user.username}!")

        #makes both screens and puts them into the stacked widget
        self.cars_frame = CarsFrame(self.user, self)
        self.logs_frame = LogsFrame(self)

        self.ui.mainStackedWidget.addWidget(self.cars_frame)
        self.ui.mainStackedWidget.addWidget(self.logs_frame)
        self.ui.mainStackedWidget.setCurrentWidget(self.cars_frame)

        #sets up the log out button
        self.ui.logoutButton.clicked.connect(self.logout)

    def show_logs(self, car):
        #switches to the maintenance log page for the car the user selected
        self.logs_frame.load_car(car)
        self.ui.mainStackedWidget.setCurrentWidget(self.logs_frame)

    def show_cars(self):
        #goes back into the garage screen and refreshes the list
        self.cars_frame.refresh_cars()
        self.ui.mainStackedWidget.setCurrentWidget(self.cars_frame)

    def logout(self):
        #goes back into the login window
        from gui.login_window import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.show()
        self.close()