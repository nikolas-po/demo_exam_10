import sys
from itertools import product

import PySide6
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QApplication, QDialog, QMainWindow, QMessageBox, QWidget,QHeaderView

from add_window_ui import Ui_Dialog as Ui_add_window
from conncet import *
from detail_window_ui import Ui_Dialog as Ui_detail_window
from login_window_ui import Ui_login_window
from main_window_ui import Ui_MainWindow


class LoginWindow(QWidget, Ui_login_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.login_btn.clicked.connect(self.login)

    def login(self):

        login_value = self.name_input.text()
        passw_value = self.password_input.text()

        user = check_user(login_value, passw_value)

        self.user_role = user

        if user:
            self.hide()
            self.mainWindow = MainWindow(self.user_role)
            self.mainWindow.show()
        else:
            QMessageBox.critical(self, "Error", "Не праильно что0то")


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, user_role):
        super().__init__()
        self.setupUi(self)

        self.check_admin(user_role)

        self.logout_btn.clicked.connect(self.logout)

        self.add_btn.clicked.connect(self.open_add_window)

        self.load_table()

    def logout(self):
        self.close()
        self.loginWindow = LoginWindow()
        self.loginWindow.show()

    def open_add_window(self):
        self.add_window = AddWindow()
        self.add_window.show()

    def check_admin(self, user_role):
        if user_role[-1] != 2:
            self.add_btn.hide()
            self.red_btn.hide()
            self.del_btn.hide()

    def load_table(self):
        produccts = get_all_products()
        headers = [
            "№",
            "Название",
            "Категория",
            "Производитель",
            "Кол-во",
            "Удинца изм.",
            "Цена",
        ]
        model = QStandardItemModel()
        model.setHorizontalHeaderLabels(headers)
        for product in produccts:
            row_item = []
            for value in product:
                item = QStandardItem(str(value))
                row_item.append(item)
            model.appendRow(row_item)

        self.tovar_list.setModel(model)

        self.tovar_list.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)


class AddWindow(QDialog, Ui_add_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()

    sys.exit(app.exec())
