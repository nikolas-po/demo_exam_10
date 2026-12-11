import sys
from itertools import product
from os import name

import PySide6
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QWidget,
)

import main_window_ui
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

        self.tovar_list.doubleClicked.connect(self.detail_load_window)

        self.del_btn.clicked.connect(self.delete_product)

        self.red_btn.clicked.connect(self.open_red_window)

    def logout(self):
        self.close()
        self.loginWindow = LoginWindow()
        self.loginWindow.show()

    def open_add_window(self):
        self.add_window = AddWindow()
        if self.add_window.exec():
            self.load_table()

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

        self.tovar_list.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

    def detail_load_window(self, index):

        row = index.row()

        id_index = self.tovar_list.model().index(row, 0)
        product_id = self.tovar_list.model().data(id_index)

        product_data = get_product_by_id(product_id)

        if product_data:
            self.detail_window = DetailWindow(product_data)
            self.detail_window.show()


    def delete_product(self):

        index = self.tovar_list.currentIndex()
        if not index.isValid():
            return

        row = index.row()

        id_index = self.tovar_list.model().index(row, 0)
        product_id = self.tovar_list.model().data(id_index)

        if delete_product(product_id):
            self.load_table()


    def open_red_window(self):
        index = self.tovar_list.currentIndex()
        if not index.isValid():
            return

        row = index.row()
        id_index = self.tovar_list.model().index(row, 0)
        product_id = self.tovar_list.model().data(id_index)

        product_data = get_product_by_id(product_id)

        if product_data:
            self.red_window = RedWindow(product_data)
            if self.red_window.exec():
                self.load_table()

class DetailWindow(QWidget, Ui_detail_window):
    def __init__(self, product_data):
        super().__init__()
        self.setupUi(self)

        (
            self.product_id,
            title,
            id_category,
            id_manufacturer,
            ingredients,
            unit,
            price,
            imgs,
            count,
        ) = product_data

        self.setWindowTitle(f"{title}")
        self.name.setText(f"{title}")
        self.category.setText(f"{self.category.text()}{id_category}")
        self.manufacture.setText(f"{self.manufacture.text()}{id_manufacturer}")
        self.ingredients.setWordWrap(True)
        self.ingredients.setText(f"{self.ingredients.text()}{ingredients}")
        self.unit.setText(f"{self.unit.text()}{unit}")
        self.price.setText(f"{self.price.text()}{price} руб.")
        self.img.setText(f"{imgs}")
        self.count.setText(f"{self.count.text()}{count}")


class AddWindow(QDialog, Ui_add_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.load_combobox_data()

        self.buttonBox.accepted.disconnect()
        self.buttonBox.accepted.connect(self.save_new_product)

    def save_new_product(self):

        name = self.title_input.text().strip()

        cat = self.category.currentData()

        man = self.manufacture.currentData()

        ingr = self.ingr_input.text().strip()

        unit = self.unit_input.text().strip()

        price = self.price_spinbox.value()

        count = self.count_spinbox.value()

        img = self.img_input.text().strip()

        set_product(
            name,
            cat,
            man,
            ingr,
            unit,
            price,
            img,
            count,
        )
        self.accept()

    def load_combobox_data(self):
        cats = get_all_categorues()

        for c_id,c_title in cats:
            self.category.addItem(str(c_title),c_id)
        mans = get_all_manufactures()

        for m_id,m_title in mans:
            self.manufacture.addItem(str(m_title),m_id)

class RedWindow(QDialog,Ui_add_window):
    def __init__(self,product_data):
        super().__init__()
        self.setupUi(self)
        self.load_combobox_data()
        (
            self.product_id,
            title,
            id_category,
            id_manufacturer,
            ingredients,
            unit,
            price,
            imgs,
            count,
        ) = product_data

        self.setWindowTitle(f"Редактирование: {title}")
        self.title_input.setText(str(title))

        cat_index = self.category.findText(str(id_category))
        if cat_index != -1:
            self.category.setCurrentIndex(cat_index)

        man_index = self.manufacture.findText(str(id_manufacturer))
        if man_index != -1:
            self.manufacture.setCurrentIndex(man_index)


        self.ingr_input.setText(str(ingredients))
        self.unit_input.setText(str(unit))
        self.price_spinbox.setValue(int(price))
        self.img_input.setText(str(imgs))
        self.count_spinbox.setValue(int(count))

        self.buttonBox.accepted.disconnect()
        self.buttonBox.accepted.connect(self.save_red_product)



    def load_combobox_data(self):
            cats = get_all_categorues()
            for c_id, c_title in cats:
                self.category.addItem(str(c_title), c_id)

            mans = get_all_manufactures()
            for m_id, m_title in mans:
                self.manufacture.addItem(str(m_title), m_id)

    def save_red_product(self):
        name = self.title_input.text().strip()
        cat = self.category.currentData()
        man = self.manufacture.currentData()
        ingr = self.ingr_input.text().strip()
        unit = self.unit_input.text().strip()
        price = self.price_spinbox.value()
        count = self.count_spinbox.value()
        img = self.img_input.text().strip()

        update_product(self.product_id, name, cat, man, ingr, unit, price, img, count)
        self.accept()
if __name__ == "__main__":
    app = QApplication(sys.argv)

    login_window = LoginWindow()
    login_window.show()

    sys.exit(app.exec())
