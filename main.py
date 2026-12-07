"""The main file so entry point"""
import sys
from PyQt6.QtWidgets import QApplication
from gui.login_window import LoginWindow
from gui.main_window import MainWindow


def main():
    """starts the storage, makes the PyQt6 applications, and starts the GUI"""
    # makes application show windows
    application = QApplication([])

    login_window = LoginWindow()
    login_window.show()

    application.exec()

if __name__ == "__main__":
    main()