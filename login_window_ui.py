# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login_window.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)

class Ui_login_window(object):
    def setupUi(self, login_window):
        if not login_window.objectName():
            login_window.setObjectName(u"login_window")
        login_window.resize(538, 626)
        login_window.setStyleSheet(u"background-color:#D3D3D3;\n"
"color:black;\n"
"font: 12pt \"Calibri\";")
        self.widget = QWidget(login_window)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(20, 90, 491, 471))
        self.login_lt = QVBoxLayout(self.widget)
        self.login_lt.setObjectName(u"login_lt")
        self.login_lt.setContentsMargins(0, 0, 0, 0)
        self.login_lb = QLabel(self.widget)
        self.login_lb.setObjectName(u"login_lb")
        self.login_lb.setStyleSheet(u"background:none;\n"
"font:32px;")
        self.login_lb.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.login_lt.addWidget(self.login_lb)

        self.name_lt = QVBoxLayout()
        self.name_lt.setObjectName(u"name_lt")
        self.name_lb = QLabel(self.widget)
        self.name_lb.setObjectName(u"name_lb")
        self.name_lb.setStyleSheet(u"background:none;\n"
"font:20px;\n"
"color:black;")
        self.name_lb.setMargin(0)

        self.name_lt.addWidget(self.name_lb)

        self.name_input = QLineEdit(self.widget)
        self.name_input.setObjectName(u"name_input")
        self.name_input.setStyleSheet(u"border:1px solid black;\n"
"border-radius:5px;\n"
"padding:10px;\n"
"margin:0")

        self.name_lt.addWidget(self.name_input)


        self.login_lt.addLayout(self.name_lt)

        self.password_lt = QVBoxLayout()
        self.password_lt.setObjectName(u"password_lt")
        self.password_lb = QLabel(self.widget)
        self.password_lb.setObjectName(u"password_lb")
        self.password_lb.setStyleSheet(u"background:none;\n"
"font:20px;\n"
"color:black")

        self.password_lt.addWidget(self.password_lb)

        self.password_input = QLineEdit(self.widget)
        self.password_input.setObjectName(u"password_input")
        self.password_input.setStyleSheet(u"border:1px solid black;\n"
"border-radius:5px;\n"
"padding:10px;\n"
"margin:0")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.password_lt.addWidget(self.password_input)


        self.login_lt.addLayout(self.password_lt)

        self.login_btn = QPushButton(self.widget)
        self.login_btn.setObjectName(u"login_btn")
        self.login_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.login_btn.setStyleSheet(u"background-color:orange;\n"
"font-size:20px;\n"
"border:1px solid black;\n"
"border-radius:5px;\n"
"padding:5px;\n"
"margin-top:10px")

        self.login_lt.addWidget(self.login_btn)


        self.retranslateUi(login_window)

        QMetaObject.connectSlotsByName(login_window)
    # setupUi

    def retranslateUi(self, login_window):
        login_window.setWindowTitle(QCoreApplication.translate("login_window", u"login_window", None))
        self.login_lb.setText(QCoreApplication.translate("login_window", u"\u0412\u0445\u043e\u0434", None))
        self.name_lb.setText(QCoreApplication.translate("login_window", u"\u0418\u043c\u044f", None))
        self.name_input.setPlaceholderText(QCoreApplication.translate("login_window", u"\u0418\u043c\u044f", None))
        self.password_lb.setText(QCoreApplication.translate("login_window", u"\u041f\u0430\u0440\u043e\u043b\u044c", None))
        self.password_input.setPlaceholderText(QCoreApplication.translate("login_window", u"\u041f\u0430\u0440\u043e\u043b\u044c", None))
        self.login_btn.setText(QCoreApplication.translate("login_window", u"\u0412\u043e\u0439\u0442\u0438", None))
    # retranslateUi

