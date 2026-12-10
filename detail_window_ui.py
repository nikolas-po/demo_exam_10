# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'detail_window.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QLabel,
    QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(654, 468)
        Dialog.setStyleSheet(u"background-color:#D3D3D3;\n"
"color:black;\n"
"font: 12pt \"Calibri\";")
        self.widget = QWidget(Dialog)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(20, 50, 621, 341))
        self.gridLayout = QGridLayout(self.widget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.img = QLabel(self.widget)
        self.img.setObjectName(u"img")
        self.img.setStyleSheet(u"border:1px solid black;")
        self.img.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.img, 0, 0, 5, 1)

        self.name = QLabel(self.widget)
        self.name.setObjectName(u"name")
        self.name.setStyleSheet(u"font-size:24pt;")
        self.name.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.name, 0, 1, 1, 2)

        self.category = QLabel(self.widget)
        self.category.setObjectName(u"category")
        self.category.setStyleSheet(u"font-size:16pt;")

        self.gridLayout.addWidget(self.category, 1, 1, 1, 2)

        self.manufacture = QLabel(self.widget)
        self.manufacture.setObjectName(u"manufacture")
        self.manufacture.setStyleSheet(u"font-size:16pt;")

        self.gridLayout.addWidget(self.manufacture, 2, 1, 1, 2)

        self.price = QLabel(self.widget)
        self.price.setObjectName(u"price")
        self.price.setStyleSheet(u"font-size:16pt;")

        self.gridLayout.addWidget(self.price, 3, 1, 1, 1)

        self.count = QLabel(self.widget)
        self.count.setObjectName(u"count")
        self.count.setStyleSheet(u"font-size:16pt;")

        self.gridLayout.addWidget(self.count, 3, 2, 1, 1)

        self.ingredients = QLabel(self.widget)
        self.ingredients.setObjectName(u"ingredients")
        self.ingredients.setStyleSheet(u"font-size:16pt;")
        self.ingredients.setAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.ingredients, 4, 1, 1, 2)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"detail_window", None))
        self.img.setText(QCoreApplication.translate("Dialog", u"\u0424\u043e\u0442\u043e", None))
        self.name.setText(QCoreApplication.translate("Dialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.category.setText(QCoreApplication.translate("Dialog", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f:", None))
        self.manufacture.setText(QCoreApplication.translate("Dialog", u"\u041f\u0440\u043e\u0438\u0437\u0432\u043e\u0434\u0438\u0442\u0435\u043b\u044c:", None))
        self.price.setText(QCoreApplication.translate("Dialog", u"\u0426\u0435\u043d\u0430:", None))
        self.count.setText(QCoreApplication.translate("Dialog", u"\u041a\u043e\u043b-\u0432\u043e:", None))
        self.ingredients.setText(QCoreApplication.translate("Dialog", u"\u0421\u043e\u0441\u0442\u0430\u0432:", None))
    # retranslateUi

