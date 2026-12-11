import PySide6
import sys
from PySide6.QtWidgets import QApplication,QMainWindow, QMessageBox,QWidget,QDialog
from login_window_ui import Ui_login_window
from main_window_ui import Ui_MainWindow
from detail_window_ui import Ui_Dialog as Ui_detail_window
from add_window_ui import Ui_Dialog as Ui_add_window
from conncet import *

class LoginWindow(QWidget,Ui_login_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.login_btn.clicked.connect(self.login)

    def login(self):

        login_value = self.name_input.text()
        passw_value = self.password_input.text()

        user = check_user(login_value,passw_value)

        self.user_role = user

        if user:
            self.hide()
            self.mainWindow = MainWindow(self.user_role)
            self.mainWindow.show()
        else:
            QMessageBox.critical(self,'Error','Не праильно что0то')


class MainWindow(QMainWindow,Ui_MainWindow):
    def __init__(self,user_role):
        super().__init__()
        self.setupUi(self)

        self.check_admin(user_role)

        self.logout_btn.clicked.connect(self.logout)


        self.add_btn.clicked.connect(self.open_add_window)

    def logout(self):
        self.close()
        self.loginWindow = LoginWindow()
        self.loginWindow.show()

    def open_add_window(self):
        self.add_window = AddWindow()
        self.add_window.show()

    def check_admin(self,user_role):
        if user_role[-1]!=2:
            self.add_btn.hide()
            self.red_btn.hide()
            self.del_btn.hide()


class AddWindow(QDialog,Ui_add_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()

    sys.exit(app.exec())
