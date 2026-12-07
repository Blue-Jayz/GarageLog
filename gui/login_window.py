"""logic and such for the login window"""

from PyQt6.QtWidgets import QDialog
from gui.ui_login_window import Ui_Dialog

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)