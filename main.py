import PySide6
import sys
from PySide6.QtWidgets import QApplication,QMainWindow,QWidget,QDialog
from login_window_ui import Ui_login_window
from main_window_ui import Ui_MainWindow
from detail_window_ui import Ui_Dialog as Ui_detail_window
from add_window_ui import Ui_Dialog as Ui_add_window


class LoginWindow(QWidget,Ui_login_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.login_btn.clicked.connect(self.login)

    def login(self):
        self.close()
        self.mainWindow = MainWindow()
        self.mainWindow.show()


class MainWindow(QMainWindow,Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.logout_btn.clicked.connect(self.logout)

        self.add_btn.clicked.connect(self.open_add_window)

    def logout(self):
        self.close()
        self.loginWindow = LoginWindow()
        self.loginWindow.show()

    def open_add_window(self):
        self.add_window = AddWindow()
        self.add_window.show()


class AddWindow(QDialog,Ui_add_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()

    sys.exit(app.exec())
