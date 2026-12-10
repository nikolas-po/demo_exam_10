# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QMainWindow,
    QPushButton, QSizePolicy, QTableView, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1038, 714)
        MainWindow.setStyleSheet(u"background-color:#D3D3D3;\n"
"color:black;\n"
"font: 12pt \"Calibri\";")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.tovar_list = QTableView(self.centralwidget)
        self.tovar_list.setObjectName(u"tovar_list")
        self.tovar_list.setGeometry(QRect(0, 130, 1031, 581))
        self.tovar_list.setStyleSheet(u"border:1px solid #000080;")
        self.logout_btn = QPushButton(self.centralwidget)
        self.logout_btn.setObjectName(u"logout_btn")
        self.logout_btn.setGeometry(QRect(10, 20, 81, 21))
        self.logout_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.logout_btn.setStyleSheet(u"background-color:orange;\n"
"font-size:10px;\n"
"border:1px solid black;\n"
"border-radius:5px;")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 70, 1011, 52))
        self.cud_buttons = QHBoxLayout(self.widget)
        self.cud_buttons.setObjectName(u"cud_buttons")
        self.cud_buttons.setContentsMargins(0, 0, 0, 0)
        self.add_btn = QPushButton(self.widget)
        self.add_btn.setObjectName(u"add_btn")
        self.add_btn.setMinimumSize(QSize(0, 30))
        self.add_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.add_btn.setStyleSheet(u"background-color:orange;\n"
"font-size:20px;\n"
"border:1px solid black;\n"
"border-radius:5px;")

        self.cud_buttons.addWidget(self.add_btn)

        self.red_btn = QPushButton(self.widget)
        self.red_btn.setObjectName(u"red_btn")
        self.red_btn.setMinimumSize(QSize(0, 30))
        self.red_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.red_btn.setStyleSheet(u"background-color:orange;\n"
"font-size:20px;\n"
"border:1px solid black;\n"
"border-radius:5px;")

        self.cud_buttons.addWidget(self.red_btn)

        self.del_btn = QPushButton(self.widget)
        self.del_btn.setObjectName(u"del_btn")
        self.del_btn.setMinimumSize(QSize(0, 30))
        self.del_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.del_btn.setStyleSheet(u"background-color:orange;\n"
"font-size:20px;\n"
"border:1px solid black;\n"
"border-radius:5px;")

        self.cud_buttons.addWidget(self.del_btn)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"main_window", None))
        self.logout_btn.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0439\u0442\u0438", None))
        self.add_btn.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        self.red_btn.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.del_btn.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u0438\u0442\u044c", None))
    # retranslateUi

