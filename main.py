#the main file so entry point

import sys
from PyQt6.QtWidgets import QApplication
from gui.login_window import LoginWindow
import csv_storage


def main():
    #sets up all the storage and runs the gui
    csv_storage.start_csv()
    app = QApplication(sys.argv)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()