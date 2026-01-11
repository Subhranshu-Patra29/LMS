import sys
import subprocess
import webbrowser
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel,
    QSpacerItem, QSizePolicy, QSplashScreen, QProgressBar
)
from PyQt5.QtGui import QFont, QIcon, QColor, QPalette, QPixmap
from PyQt5.QtCore import Qt, QTimer

from login_screen import LoginScreen
from session_manager import load_session

LOGO_PATH = "app_icon.png"
PROFILE_PATH = "profile.png"
DOC_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Document Chat\\ChatBot.py"
EXAM_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie- Competitive Quiz\\ExamBot.py"
PROGRESS_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Progress Report\\StudentReport.py"
PERSONALIZED_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Personalized Learning Path\\home.py"

class AppLauncher(QWidget):
    def __init__(self, username, fname, lname, on_logout):
        super().__init__()
        self.username = username
        self.fname = fname
        self.lname = lname
        self.on_logout = on_logout
        self.setWindowTitle("ClassGenie - Home")
        self.setFixedSize(775, 600)
        self.setWindowIcon(QIcon("app_icon.png"))

        self.set_dark_theme()
        self.initUI()

    def set_dark_theme(self):
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#121212"))
        palette.setColor(QPalette.WindowText, Qt.white)
        palette.setColor(QPalette.Button, QColor("#1f1f1f"))
        palette.setColor(QPalette.ButtonText, Qt.white)
        palette.setColor(QPalette.Highlight, QColor("#6C63FF"))
        self.setPalette(palette)

    def initUI(self):
        main_layout = QHBoxLayout()
        left_layout = QVBoxLayout()
        right_layout = QVBoxLayout()

        # Left Panel
        # Logo
        logo_label = QLabel()
        pixmap = QPixmap(LOGO_PATH).scaled(150, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        logo_label.setPixmap(pixmap)
        logo_label.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(logo_label)

        # Title
        title = QLabel("Welcome to ClassGenie Launchpad")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(title)

        left_layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Buttons
        btn_virtual_teacher = self.create_button("🧑‍🏫 Virtual Teacher", self.launch_virtual_teacher)
        btn_doc_chat = self.create_button("📄 Chat With Documents", self.launch_doc_chat)
        btn_self_eval_test= self.create_button("🧠 Competitive Mock Test", self.launch_self_eval_test)
        btn_progress_report = self.create_button("📈 Student Progress Report", self.launch_progress_report)
        btn_learning_path = self.create_button("🛣️ Personalized Learning Path", self.launch_personalized_path)

        left_layout.addWidget(btn_virtual_teacher)
        left_layout.addWidget(btn_doc_chat)
        left_layout.addWidget(btn_self_eval_test)
        left_layout.addWidget(btn_progress_report)
        left_layout.addWidget(btn_learning_path)

        left_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Right side - User profile
        # Profile
        logo_label1 = QLabel()
        pixmap1 = QPixmap(PROFILE_PATH).scaled(150, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        logo_label1.setPixmap(pixmap1)
        logo_label1.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(logo_label1)

        # Title
        title = QLabel("Profile Details")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(title)

        name_label = QLabel(f"Name: {self.fname} {self.lname}")
        name_label.setFont(QFont("Arial", 12))
        name_label.setAlignment(Qt.AlignCenter)

        profile_label = QLabel(f"👤 Logged in as: {self.username}")
        profile_label.setFont(QFont("Arial", 12))
        profile_label.setAlignment(Qt.AlignLeft)

        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.logout)
        logout_btn.setStyleSheet("color: red; padding: 5px;")

        right_layout.addSpacerItem(QSpacerItem(20, 80, QSizePolicy.Minimum, QSizePolicy.Expanding))
        right_layout.addWidget(profile_label)
        right_layout.addWidget(name_label)
        right_layout.addWidget(logout_btn)
        right_layout.addSpacerItem(QSpacerItem(20, 80, QSizePolicy.Minimum, QSizePolicy.Expanding))

        main_layout.addLayout(left_layout, 2)
        main_layout.addLayout(right_layout, 1)

        self.setLayout(main_layout)

    def create_button(self, text, callback):
        button = QPushButton(text)
        button.setFont(QFont("Segoe UI", 12, QFont.Bold))
        button.setCursor(Qt.PointingHandCursor)
        button.setStyleSheet("""
            QPushButton {
                background-color: #2d2d2d;
                color: white;
                border-radius: 15px;
                padding: 12px;
                margin: 10px 20px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #6C63FF;
                color: white;
            }
        """)
        button.clicked.connect(callback)
        return button

    def launch_virtual_teacher(self):
        webbrowser.open("http://localhost:8080")

    def launch_doc_chat(self):
        subprocess.Popen(["streamlit", "run", DOC_PATH])

    def launch_self_eval_test(self):
        subprocess.Popen(["streamlit", "run", EXAM_PATH])

    def launch_progress_report(self):
        subprocess.Popen(["streamlit", "run", PROGRESS_PATH])

    def launch_personalized_path(self):
        subprocess.Popen(["streamlit", "run", PERSONALIZED_PATH])

    def logout(self):
        """Handle logout and show login screen again"""
        self.close()  # close the launcher window
        self.on_logout()  # call the callback passed during init (show_login_screen)

# Global reference to keep launcher alive
launcher = None
login_window = None

def show_splash_and_launch(username, fname, lname):
    global launcher

    # Splash screen
    splash_pix = QPixmap("app_icon.png").scaled(500, 500, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    splash = QSplashScreen(splash_pix, Qt.WindowStaysOnTopHint)
    splash.setStyleSheet("background-color: black;")
    splash.showMessage("Launching ClassGenie...", Qt.AlignBottom | Qt.AlignCenter, Qt.white)

    # Create loading bar
    progress_bar = QProgressBar(splash)
    progress_bar.setGeometry(75, splash_pix.height() - 50, 350, 20)
    progress_bar.setStyleSheet("""
        QProgressBar {
            border: 1px solid #aaa;
            border-radius: 5px;
            text-align: center;
            color: white;
        }
        QProgressBar::chunk {
            background-color: #6C63FF;
            width: 10px;
            margin: 1px;
        }
    """)
    progress_bar.setRange(0, 100)
    progress_bar.setValue(0)
    splash.show()

    def update_progress(value):
        if value <= 100:
            progress_bar.setValue(value)
        if value == 100:
            splash.finish(launcher)
            launcher.show()

    def launch_main():
        global launcher
        launcher = AppLauncher(username, fname, lname, on_logout=show_login_screen)

        # Simulate loading progress
        for i in range(0, 101, 10):
            QTimer.singleShot(i * 20, lambda v=i: update_progress(v))

    QTimer.singleShot(500, launch_main)

def show_login_screen():
    global login_window, user, fn, ln
    login_window = LoginScreen(on_login_success=show_splash_and_launch)
    login_window.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    session = load_session()
    if session["is_logged_in"]:
        show_splash_and_launch(session["username"], session["fname"], session["lname"])
    else:
        show_login_screen()
    sys.exit(app.exec_())