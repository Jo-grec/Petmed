from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QSizePolicy
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtCore import Qt

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PetMedix - Login")

        self.setup_ui()

    def setup_ui(self):
        main_layout = QHBoxLayout(self)
        
        main_layout.addStretch()
        
        content_layout = QHBoxLayout()
        content_layout.setSpacing(60)
        
        #Logo
        pixmap = QPixmap("assets/logo/petmedlogo1.png")
        self.logo_label = QLabel()
        self.logo_label.setPixmap(
            pixmap.scaled(
                300,
                350,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            )
        
        form_container = QWidget()
        form_container.setFixedWidth(380)
        
        form_layout = QVBoxLayout(form_container)
        form_layout.setContentsMargins(0, 0, 0, 0)
        form_layout.setSpacing(0)
        form_layout.setAlignment(Qt.AlignVCenter)
        
        self.welcome_label = QLabel("Welcome!")
        self.welcome_label.setObjectName("welcomeLabel")
        self.welcome_label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
                
        self.subtitle_label = QLabel("Keep Pets Healthy with Paws-itively Reliable Record-Keeping!")
        self.subtitle_label.setObjectName("subtitleLabel")
        self.subtitle_label.setWordWrap(False)
        self.subtitle_label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username/ID")
        self.username_input.setObjectName("usernameInput")
        self.username_input.setFixedWidth(310)
            
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setObjectName("passwordInput")
        self.password_input.setFixedWidth(310)
        
        self.login_button = QPushButton("Login")
        self.login_button.setObjectName("loginButton")
        self.login_button.setFixedWidth(115)
        
        self.forgot_password_button = QPushButton("Forgot Password?")
        self.forgot_password_button.setObjectName("forgotPasswordButton")
        self.forgot_password_button.setFixedWidth(170)
        
        form_layout.addWidget(self.welcome_label)
        form_layout.addWidget(self.subtitle_label)
        form_layout.addSpacing(30)
        form_layout.addWidget(self.username_input)
        form_layout.addSpacing(25)
        form_layout.addWidget(self.password_input)
        form_layout.addWidget(self.forgot_password_button, alignment=Qt.AlignRight)
        form_layout.addSpacing(10)
        form_layout.addWidget(self.login_button, alignment=Qt.AlignHCenter)
        
        content_layout.addWidget(self.logo_label, alignment=Qt.AlignVCenter)
        content_layout.addWidget(form_container, alignment=Qt.AlignVCenter)        
        
        main_layout.addLayout(content_layout)
        main_layout.addStretch()
        