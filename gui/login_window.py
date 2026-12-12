# logic and such for the login window

from PyQt6.QtWidgets import QDialog, QLineEdit
from gui.ui_login_window import Ui_Dialog
import auth


class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.main_window = None

        # connects the buttons, checkboxes, and tab switch
        self.ui.loginButton_2.clicked.connect(self.login)
        self.ui.registerButton_2.clicked.connect(self.register)
        self.ui.showPasswordCheckBox.toggled.connect(self.show_login_password)
        self.ui.showPasswordCheckBox_2.toggled.connect(self.show_register_password)
        self.ui.tabLoginRegister.currentChanged.connect(self.tab_changed)

    def tab_changed(self, index):
        # removes the old error text and sets which button the Enter key will trigger
        self.ui.statusLabel.setText("")
        self.ui.statusLabel_2.setText("")

        if index == 0:
            self.ui.loginButton_2.setDefault(True)
            self.ui.registerButton_2.setDefault(False)
        else:
            self.ui.loginButton_2.setDefault(False)
            self.ui.registerButton_2.setDefault(True)

    def show_login_password(self, checked):
        # hides or shows the login password
        if checked:
            self.ui.loginPasswordLineEdit.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.ui.loginPasswordLineEdit.setEchoMode(QLineEdit.EchoMode.Password)

    def show_register_password(self, checked):
        # hides or shows the register password boxes
        if checked:
            self.ui.regsiterPasswordLineEdit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.ui.registerConfirmPasswordLineEdit.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.ui.regsiterPasswordLineEdit.setEchoMode(QLineEdit.EchoMode.Password)
            self.ui.registerConfirmPasswordLineEdit.setEchoMode(QLineEdit.EchoMode.Password)

    def login(self):
        username = self.ui.loginUsernameLineEdit.text()
        password = self.ui.loginPasswordLineEdit.text()

        user, error = auth.login_user(username, password)

        if user is None:
            self.ui.statusLabel.setText(error)
        else:
            self.ui.statusLabel.setText("")
            self.ui.loginPasswordLineEdit.clear()
            self.open_dashboard(user)

    def register(self):
        username = self.ui.regsiterUsernameLineEdit.text()
        password = self.ui.regsiterPasswordLineEdit.text()
        confirm = self.ui.registerConfirmPasswordLineEdit.text()

        user, error = auth.register_user(username, password, confirm)

        if user is None:
            self.ui.statusLabel_2.setText(error)
        else:
            self.ui.statusLabel_2.setText("")
            self.ui.regsiterUsernameLineEdit.clear()
            self.ui.regsiterPasswordLineEdit.clear()
            self.ui.registerConfirmPasswordLineEdit.clear()
            self.open_dashboard(user)

    def open_dashboard(self, user):
        from gui.main_window import MainWindow
        self.main_window = MainWindow(user)
        self.main_window.show()
        self.close()