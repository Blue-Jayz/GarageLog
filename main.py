"""The main file so entry point"""
from PyQt6.QtWidgets import QApplication


def main():
    """starts the storage, makes the PyQt6 applications, and starts the GUI"""
    # makes application show windows
    application = QApplication([])



    application.exec()

if __name__ == "__main__":
    main()