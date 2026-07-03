import sys
from PySide6.QtWidgets import QApplication
from ui.login.login import LoginWindow

def load_stylesheet(app):
    with open("styles/main.qss", "r") as file:
        app.setStyleSheet(file.read())

def main():
    app = QApplication(sys.argv)

    load_stylesheet(app)
    
    window = LoginWindow()
    window.showMaximized()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()