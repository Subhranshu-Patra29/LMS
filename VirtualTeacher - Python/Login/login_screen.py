# # login_screen.py
# from PyQt5.QtWidgets import (
#     QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
#     QSizePolicy, QSpacerItem, QFrame
# )
# from PyQt5.QtGui import QFont, QColor, QPalette, QPixmap
# from PyQt5.QtCore import Qt
# from session_manager import save_session

# LOGO_PATH = "app_icon.png"


# class LoginScreen(QWidget):
#     def __init__(self, on_login_success, on_register=None):
#         super().__init__()
#         self.on_login_success = on_login_success
#         self.on_register = on_register
#         self.setWindowTitle("Login - ClassGenie")
#         self.setFixedSize(700, 400)   # wider window for split design
#         self.set_dark_theme()
#         self.initUI()

#     def set_dark_theme(self):
#         palette = QPalette()
#         palette.setColor(QPalette.Window, QColor("#121212"))
#         palette.setColor(QPalette.WindowText, Qt.white)
#         palette.setColor(QPalette.Base, QColor("#1E1E1E"))
#         palette.setColor(QPalette.Text, Qt.white)
#         self.setPalette(palette)

#     def initUI(self):
#         main_layout = QHBoxLayout(self)
#         main_layout.setContentsMargins(0, 0, 0, 0)

#         # ==== LEFT SIDE (Logo + Title) ====
#         left_frame = QFrame()
#         left_frame.setStyleSheet("""
#             QFrame {
#                 background-color: #1E1E1E;
#                 border-top-left-radius: 15px;
#                 border-bottom-left-radius: 15px;
#             }
#         """)
#         left_layout = QVBoxLayout(left_frame)
#         left_layout.setAlignment(Qt.AlignCenter)

#         # Logo
#         logo_label = QLabel()
#         pixmap = QPixmap(LOGO_PATH).scaled(
#             180, 120,
#             Qt.KeepAspectRatio,
#             Qt.SmoothTransformation
#         )
#         logo_label.setPixmap(pixmap)
#         logo_label.setAlignment(Qt.AlignCenter)
#         left_layout.addWidget(logo_label)

#         # Title
#         title = QLabel("Welcome to ClassGenie")
#         title.setFont(QFont("Segoe UI", 20, QFont.Bold))
#         title.setStyleSheet("color: white; margin-top: 20px;")
#         title.setAlignment(Qt.AlignCenter)
#         left_layout.addWidget(title)

#         # ==== RIGHT SIDE (Form) ====
#         right_frame = QFrame()
#         right_frame.setStyleSheet("""
#             QFrame {
#                 background-color: #121212;
#                 border-top-right-radius: 15px;
#                 border-bottom-right-radius: 15px;
#             }
#         """)
#         right_layout = QVBoxLayout(right_frame)
#         right_layout.setContentsMargins(40, 40, 40, 40)
#         right_layout.setAlignment(Qt.AlignCenter)

#         # Username input
#         self.username_input = QLineEdit()
#         self.username_input.setPlaceholderText("Enter Username")
#         self.username_input.setStyleSheet("""
#             QLineEdit {
#                 padding: 12px;
#                 border-radius: 8px;
#                 background-color: #2b2b2b;
#                 border: 1px solid #444;
#                 color: white;
#                 font-size: 14px;
#             }
#             QLineEdit:focus {
#                 border: 1px solid #6C63FF;
#             }
#         """)
#         right_layout.addWidget(self.username_input)

#         # Password input
#         self.password_input = QLineEdit()
#         self.password_input.setPlaceholderText("Enter Password")
#         self.password_input.setEchoMode(QLineEdit.Password)
#         self.password_input.setStyleSheet("""
#             QLineEdit {
#                 padding: 12px;
#                 border-radius: 8px;
#                 background-color: #2b2b2b;
#                 border: 1px solid #444;
#                 color: white;
#                 font-size: 14px;
#             }
#             QLineEdit:focus {
#                 border: 1px solid #6C63FF;
#             }
#         """)
#         right_layout.addWidget(self.password_input)

#         # Login button
#         login_btn = QPushButton("Login")
#         login_btn.clicked.connect(self.login)
#         login_btn.setCursor(Qt.PointingHandCursor)
#         login_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #6C63FF;
#                 color: white;
#                 padding: 12px;
#                 border-radius: 8px;
#                 font-size: 14px;
#                 font-weight: bold;
#                 margin-top: 15px;
#             }
#             QPushButton:hover {
#                 background-color: #7d75ff;
#             }
#             QPushButton:pressed {
#                 background-color: #5a52d5;
#             }
#         """)
#         right_layout.addWidget(login_btn)

#         # Register link
#         register_btn = QPushButton("Don't have an account? Register")
#         register_btn.setCursor(Qt.PointingHandCursor)
#         register_btn.setFlat(True)
#         register_btn.setStyleSheet("""
#             QPushButton {
#                 color: #6C63FF;
#                 font-size: 13px;
#                 text-decoration: underline;
#             }
#             QPushButton:hover {
#                 color: #8b84ff;
#             }
#         """)
#         if self.on_register:
#             register_btn.clicked.connect(self.on_register)
#         right_layout.addWidget(register_btn, alignment=Qt.AlignCenter)

#         # ==== Combine left + right ====
#         main_layout.addWidget(left_frame, 1)
#         main_layout.addWidget(right_frame, 1)

#     def login(self):
#         username = self.username_input.text().strip()
#         password = self.password_input.text().strip()

#         if username and password:
#             save_session(username)  # later: validate via MySQL
#             self.on_login_success(username)
#             self.close()

# login_screen.py

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QFrame, QMessageBox
)
from PyQt5.QtGui import QFont, QColor, QPalette, QPixmap, QIcon
from PyQt5.QtCore import Qt
from session_manager import save_session
from db import get_Connection

LOGO_PATH = "app_icon.png"
BG_IMAGE_PATH = "background.png"   # optional (for image background)


class LoginScreen(QWidget):
    def __init__(self, on_login_success, on_register=None):
        super().__init__()
        self.on_login_success = on_login_success
        self.on_register = on_register
        self.setWindowTitle("Login - ClassGenie")
        self.setFixedSize(750, 420)   # wider window
        self.setWindowIcon(QIcon("app_icon.png"))
        self.set_dark_theme()
        self.initUI()

    def set_dark_theme(self):
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#121212"))
        palette.setColor(QPalette.WindowText, Qt.white)
        palette.setColor(QPalette.Base, QColor("#1E1E1E"))
        palette.setColor(QPalette.Text, Qt.white)
        self.setPalette(palette)

    def initUI(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # ==== LEFT SIDE (Logo + Title with background) ====
        left_frame = QFrame()
        left_frame.setMinimumWidth(320)
        left_frame.setStyleSheet(f"""
            QFrame {{
                background-image: url('{BG_IMAGE_PATH}');
                   background-position: center;
                   background-repeat: no-repeat;
            }}
        """)
        left_layout = QVBoxLayout(left_frame)
        left_layout.setAlignment(Qt.AlignCenter)

        # Logo
        logo_label = QLabel()
        pixmap = QPixmap(LOGO_PATH).scaled(
            160, 160,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        logo_label.setPixmap(pixmap)
        logo_label.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(logo_label)

        # Title
        title = QLabel("Welcome to ClassGenie")
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title.setStyleSheet("color: white; margin-top: 20px;")
        title.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(title)

        # ==== RIGHT SIDE (Form) ====
        right_frame = QFrame()
        right_frame.setStyleSheet("""
            QFrame {
                background-color: #121212;
                border-top-right-radius: 15px;
                border-bottom-right-radius: 15px;
            }
        """)
        right_layout = QVBoxLayout(right_frame)
        right_layout.setContentsMargins(40, 40, 40, 40)
        right_layout.setAlignment(Qt.AlignCenter)

        # Username input
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter Username")
        self.username_input.setStyleSheet(self.input_style())
        right_layout.addWidget(self.username_input)

        # Password input
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet(self.input_style())
        right_layout.addWidget(self.password_input)

        # Login button
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.login)
        login_btn.setCursor(Qt.PointingHandCursor)
        login_btn.setStyleSheet(self.button_style())
        right_layout.addWidget(login_btn)

        # ==== Combine left + right ====
        main_layout.addWidget(left_frame, 1)
        main_layout.addWidget(right_frame, 1)

    def login(self):
        email = self.username_input.text().strip()
        password = self.password_input.text().strip()

        conn = get_Connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()
        print(user)

        cursor.close()
        conn.close()

        if user:
            QMessageBox.information(self, "Login Success", "Relaunch Application to go to HOME Screen!")
            save_session(user[0], user[1], user[3], user[4])   # or store whole user dict
            self.close()
        else:
            QMessageBox.warning(self, "Login Failed", "Invalid email or password")
    
    def input_style(self):
        return """
            QLineEdit {
                padding: 12px;
                border-radius: 8px;
                background-color: #2b2b2b;
                border: 1px solid #444;
                color: white;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #6C63FF;
            }
        """

    def button_style(self):
        return """
            QPushButton {
                background-color: #6C63FF;
                color: white;
                padding: 12px;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                margin-top: 15px;
            }
            QPushButton:hover {
                background-color: #7d75ff;
            }
            QPushButton:pressed {
                background-color: #5a52d5;
            }
        """
