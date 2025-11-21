# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'LoginDialog.ui'
##
## Created by: Qt User Interface Compiler version 6.5.1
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)
import resources_rc

class Ui_LoginDialog(object):
    def setupUi(self, LoginDialog):
        if not LoginDialog.objectName():
            LoginDialog.setObjectName(u"LoginDialog")
        LoginDialog.setWindowModality(Qt.ApplicationModal)
        LoginDialog.resize(300, 120)
        LoginDialog.setMinimumSize(QSize(300, 120))
        LoginDialog.setMaximumSize(QSize(300, 120))
        icon = QIcon()
        icon.addFile(u":/res/Avatar.png", QSize(), QIcon.Normal, QIcon.Off)
        LoginDialog.setWindowIcon(icon)
        LoginDialog.setModal(True)
        self.verticalLayout = QVBoxLayout(LoginDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setLabelAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)
        self.formLayout.setFormAlignment(Qt.AlignRight|Qt.AlignTop|Qt.AlignTrailing)
        self.formLayout.setVerticalSpacing(12)
        self.formLayout.setContentsMargins(-1, -1, 20, -1)
        self.label = QLabel(LoginDialog)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(100, 0))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.formLayout.setWidget(0, QFormLayout.LabelRole, self.label)

        self.userid = QLineEdit(LoginDialog)
        self.userid.setObjectName(u"userid")
        self.userid.setMinimumSize(QSize(150, 0))
        self.userid.setMaximumSize(QSize(150, 16777215))
        font1 = QFont()
        font1.setPointSize(11)
        self.userid.setFont(font1)

        self.formLayout.setWidget(0, QFormLayout.FieldRole, self.userid)

        self.label_2 = QLabel(LoginDialog)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(100, 0))
        self.label_2.setFont(font)
        self.label_2.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.formLayout.setWidget(1, QFormLayout.LabelRole, self.label_2)

        self.password = QLineEdit(LoginDialog)
        self.password.setObjectName(u"password")
        self.password.setMinimumSize(QSize(150, 0))
        self.password.setMaximumSize(QSize(150, 16777215))
        self.password.setFont(font1)
        self.password.setEchoMode(QLineEdit.Password)

        self.formLayout.setWidget(1, QFormLayout.FieldRole, self.password)


        self.verticalLayout.addLayout(self.formLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(16)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btnLogin = QPushButton(LoginDialog)
        self.btnLogin.setObjectName(u"btnLogin")
        self.btnLogin.setMinimumSize(QSize(0, 35))

        self.horizontalLayout.addWidget(self.btnLogin)

        self.btnExit = QPushButton(LoginDialog)
        self.btnExit.setObjectName(u"btnExit")
        self.btnExit.setMinimumSize(QSize(0, 35))

        self.horizontalLayout.addWidget(self.btnExit)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.retranslateUi(LoginDialog)

        QMetaObject.connectSlotsByName(LoginDialog)
    # setupUi

    def retranslateUi(self, LoginDialog):
        LoginDialog.setWindowTitle(QCoreApplication.translate("LoginDialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("LoginDialog", u"BPM\u8d26\u53f7\uff1a", None))
        self.label_2.setText(QCoreApplication.translate("LoginDialog", u"BPM\u5bc6\u7801\uff1a", None))
        self.btnLogin.setText(QCoreApplication.translate("LoginDialog", u"\u767b\u5f55", None))
        self.btnExit.setText(QCoreApplication.translate("LoginDialog", u"\u53d6\u6d88 ", None))
    # retranslateUi

