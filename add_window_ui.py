# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'add_window.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QHBoxLayout, QLabel, QLineEdit,
    QSizePolicy, QSpinBox, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(652, 436)
        Dialog.setStyleSheet(u"background-color:#D3D3D3;\n"
"color:black;\n"
"font: 12pt \"Calibri\";")
        self.buttonBox = QDialogButtonBox(Dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(500, 320, 121, 32))
        self.buttonBox.setStyleSheet(u"background-color:orange;\n"
"font-size:15px;\n"
"border:1px solid black;\n"
"border-radius:5px;\n"
"padding:10px")
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)
        self.title_input = QLineEdit(Dialog)
        self.title_input.setObjectName(u"title_input")
        self.title_input.setGeometry(QRect(60, 60, 261, 26))
        self.title_input.setStyleSheet(u"border:1px solid black;\n"
"border-radius:5px;")
        self.ingr_input = QLineEdit(Dialog)
        self.ingr_input.setObjectName(u"ingr_input")
        self.ingr_input.setGeometry(QRect(350, 180, 261, 121))
        self.ingr_input.setStyleSheet(u"border:1px solid black;\n"
"border-radius:5px;")
        self.ingr_input.setAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.layoutWidget = QWidget(Dialog)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(350, 60, 261, 26))
        self.comboboxs_lt = QHBoxLayout(self.layoutWidget)
        self.comboboxs_lt.setObjectName(u"comboboxs_lt")
        self.comboboxs_lt.setContentsMargins(0, 0, 0, 0)
        self.category = QComboBox(self.layoutWidget)
        self.category.setObjectName(u"category")
        self.category.setStyleSheet(u"border:1px solid black;\n"
"border-radius:5px;")

        self.comboboxs_lt.addWidget(self.category)

        self.manufacture = QComboBox(self.layoutWidget)
        self.manufacture.setObjectName(u"manufacture")
        self.manufacture.setStyleSheet(u"border:1px solid black;\n"
"border-radius:5px;")

        self.comboboxs_lt.addWidget(self.manufacture)

        self.layoutWidget1 = QWidget(Dialog)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(490, 100, 126, 31))
        self.count_lt = QHBoxLayout(self.layoutWidget1)
        self.count_lt.setObjectName(u"count_lt")
        self.count_lt.setContentsMargins(0, 0, 0, 0)
        self.count_lb = QLabel(self.layoutWidget1)
        self.count_lb.setObjectName(u"count_lb")

        self.count_lt.addWidget(self.count_lb)

        self.count_spinbox = QSpinBox(self.layoutWidget1)
        self.count_spinbox.setObjectName(u"count_spinbox")
        self.count_spinbox.setStyleSheet(u"")

        self.count_lt.addWidget(self.count_spinbox)

        self.layoutWidget2 = QWidget(Dialog)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(350, 100, 115, 31))
        self.price_lt = QHBoxLayout(self.layoutWidget2)
        self.price_lt.setObjectName(u"price_lt")
        self.price_lt.setContentsMargins(0, 0, 0, 0)
        self.price_lb = QLabel(self.layoutWidget2)
        self.price_lb.setObjectName(u"price_lb")

        self.price_lt.addWidget(self.price_lb)

        self.price_spinbox = QSpinBox(self.layoutWidget2)
        self.price_spinbox.setObjectName(u"price_spinbox")
        self.price_spinbox.setStyleSheet(u"")

        self.price_lt.addWidget(self.price_spinbox)

        self.img_input = QLineEdit(Dialog)
        self.img_input.setObjectName(u"img_input")
        self.img_input.setGeometry(QRect(60, 110, 261, 191))
        self.img_input.setStyleSheet(u"border:1px solid black;")
        self.img_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.unit_input = QLineEdit(Dialog)
        self.unit_input.setObjectName(u"unit_input")
        self.unit_input.setGeometry(QRect(350, 140, 201, 26))
        self.unit_input.setStyleSheet(u"border:1px solid black;\n"
"border-radius:5px;")

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"add_window", None))
        self.title_input.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.ingr_input.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0421\u043e\u0441\u0442\u0430\u0432", None))
        self.category.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f", None))
        self.manufacture.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u041f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u0438\u0442\u0435\u043b\u044c", None))
        self.count_lb.setText(QCoreApplication.translate("Dialog", u"\u041a\u043e\u043b-\u0432\u043e", None))
        self.price_lb.setText(QCoreApplication.translate("Dialog", u"\u0426\u0435\u043d\u0430", None))
        self.img_input.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0424\u043e\u0442\u043e", None))
        self.unit_input.setPlaceholderText(QCoreApplication.translate("Dialog", u"\u0415\u0434\u0438\u043d\u0438\u0446\u0430 \u0438\u0437\u043c\u0438\u0440\u0435\u043d\u0438\u044f", None))
    # retranslateUi

