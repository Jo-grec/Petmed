from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PetMedix - Login")

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        title = QLabel("PetMedix Login")
        title.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)

        self.setLayout(layout)