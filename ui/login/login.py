from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QSizePolicy
from PySide6.QtGui import QPixmap, QIcon, QAction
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
        
        #Form Container 
        form_container = QWidget()
        form_container.setFixedWidth(450)
        
        form_layout = QVBoxLayout(form_container)
        form_layout.setContentsMargins(0, 0, 0, 0)
        form_layout.setSpacing(0)
        form_layout.setAlignment(Qt.AlignVCenter)
        
        #Welcome and Subtitle Labels
        self.welcome_label = QLabel("Welcome!")
        self.welcome_label.setObjectName("welcomeLabel")
        self.welcome_label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
                
        self.subtitle_label = QLabel("Keep Pets Healthy with Paws-itively Reliable Record-Keeping!")
        self.subtitle_label.setObjectName("subtitleLabel")
        self.subtitle_label.setWordWrap(False)
        self.subtitle_label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        
        #Username and Password Input Fields
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username/ID")
        self.username_input.setObjectName("usernameInput")
        self.username_input.setFixedWidth(310)
        
        spacer_pixmap = QPixmap(6, 1)
        spacer_pixmap.fill(Qt.transparent)

        spacer_action = QAction(QIcon(spacer_pixmap), "", self.username_input)
        self.username_input.addAction(
            spacer_action,
            QLineEdit.LeadingPosition
        )
        
        username_pixmap = QPixmap("assets/icons/usernameicon.png")
        username_pixmap = username_pixmap.scaled(
            28, 28,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        username_action = QAction(
            QIcon(username_pixmap),
            "",
            self.username_input
        )
        self.username_input.addAction(
            username_action,
            QLineEdit.LeadingPosition
        )
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setObjectName("passwordInput")
        self.password_input.setFixedWidth(310)
        
        spacer_pixmap = QPixmap(6, 1)
        spacer_pixmap.fill(Qt.transparent)

        spacer_action = QAction(QIcon(spacer_pixmap), "", self.password_input)
        self.password_input.addAction(
            spacer_action,
            QLineEdit.LeadingPosition
        )
        
        password_pixmap = QPixmap("assets/icons/passwordicon.png")
        password_pixmap = password_pixmap.scaled(
            28, 28,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        password_action = QAction(
            QIcon(password_pixmap),
            "",
            self.password_input
        )
        self.password_input.addAction(
            password_action,
            QLineEdit.LeadingPosition
        )
        
        self.login_button = QPushButton("Login")
        self.login_button.setObjectName("loginButton")
        self.login_button.setFixedWidth(115)
        
        self.forgot_password_button = QPushButton("Forgot Password?")
        self.forgot_password_button.setObjectName("forgotPasswordButton")
        self.forgot_password_button.setFixedWidth(250)
        
        self.signin_container = QHBoxLayout()
        self.signin_container.setAlignment(Qt.AlignHCenter)
        self.signin_container.setSpacing(6)
        
        self.signin_label = QLabel("New here?")
        self.signin_label.setObjectName("signinLabel")
        self.signin_label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        
        self.signin_button = QPushButton("Sign in!")
        self.signin_button.setObjectName("signInButton")
        self.signin_button.setFlat(True)
        self.signin_button.setCursor(Qt.PointingHandCursor)
        self.signin_button.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        
        self.signin_container.addWidget(self.signin_label)
        self.signin_container.addWidget(self.signin_button)
        
        self.signin_widget = QWidget()
        self.signin_widget.setLayout(self.signin_container)
        
        form_layout.addWidget(self.welcome_label)
        form_layout.addWidget(self.subtitle_label)
        form_layout.addSpacing(30)
        form_layout.addWidget(self.username_input)
        form_layout.addSpacing(25)
        form_layout.addWidget(self.password_input)
        form_layout.addWidget(self.forgot_password_button, alignment=Qt.AlignRight)
        form_layout.addSpacing(10)
        form_layout.addWidget(self.login_button, alignment=Qt.AlignHCenter)
        form_layout.addSpacing(10)
        form_layout.addWidget(self.signin_widget, alignment=Qt.AlignHCenter)
        
        content_layout.addWidget(self.logo_label, alignment=Qt.AlignVCenter)
        content_layout.addWidget(form_container, alignment=Qt.AlignVCenter)        
        
        main_layout.addLayout(content_layout)
        main_layout.addStretch()
        