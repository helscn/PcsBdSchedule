# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QVBoxLayout, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(450, 400)
        MainWindow.setMinimumSize(QSize(450, 400))
        MainWindow.setMaximumSize(QSize(450, 400))
        icon = QIcon()
        icon.addFile(u":/res/Instructions.png", QSize(), QIcon.Normal, QIcon.Off)
        MainWindow.setWindowIcon(icon)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_6 = QLabel(self.centralwidget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(100, 0))
        self.label_6.setMaximumSize(QSize(100, 16777215))
        font = QFont()
        font.setPointSize(13)
        self.label_6.setFont(font)
        self.label_6.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout.addWidget(self.label_6)

        self.lblUserName = QLabel(self.centralwidget)
        self.lblUserName.setObjectName(u"lblUserName")
        font1 = QFont()
        font1.setPointSize(12)
        self.lblUserName.setFont(font1)

        self.horizontalLayout.addWidget(self.lblUserName)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btnLogout = QPushButton(self.centralwidget)
        self.btnLogout.setObjectName(u"btnLogout")
        self.btnLogout.setMinimumSize(QSize(100, 40))
        self.btnLogout.setMaximumSize(QSize(80, 40))
        font2 = QFont()
        font2.setPointSize(12)
        font2.setBold(True)
        self.btnLogout.setFont(font2)

        self.horizontalLayout.addWidget(self.btnLogout)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setVerticalSpacing(11)
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(100, 0))
        self.label_2.setFont(font1)
        self.label_2.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.formLayout.setWidget(0, QFormLayout.LabelRole, self.label_2)

        self.editPdctno = QLineEdit(self.centralwidget)
        self.editPdctno.setObjectName(u"editPdctno")
        self.editPdctno.setMaximumSize(QSize(200, 16777215))
        font3 = QFont()
        font3.setPointSize(11)
        self.editPdctno.setFont(font3)

        self.formLayout.setWidget(0, QFormLayout.FieldRole, self.editPdctno)

        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(100, 0))
        self.label_3.setFont(font1)
        self.label_3.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.formLayout.setWidget(1, QFormLayout.LabelRole, self.label_3)

        self.editBatchno = QLineEdit(self.centralwidget)
        self.editBatchno.setObjectName(u"editBatchno")
        self.editBatchno.setMaximumSize(QSize(200, 16777215))
        self.editBatchno.setFont(font3)

        self.formLayout.setWidget(1, QFormLayout.FieldRole, self.editBatchno)

        self.label_7 = QLabel(self.centralwidget)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMinimumSize(QSize(100, 0))
        self.label_7.setFont(font1)
        self.label_7.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.formLayout.setWidget(4, QFormLayout.LabelRole, self.label_7)

        self.label_8 = QLabel(self.centralwidget)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMinimumSize(QSize(100, 0))
        self.label_8.setFont(font1)
        self.label_8.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.formLayout.setWidget(2, QFormLayout.LabelRole, self.label_8)

        self.boxProcess = QComboBox(self.centralwidget)
        self.boxProcess.setObjectName(u"boxProcess")
        self.boxProcess.setMaximumSize(QSize(200, 16777215))
        self.boxProcess.setFont(font3)

        self.formLayout.setWidget(2, QFormLayout.FieldRole, self.boxProcess)

        self.label_9 = QLabel(self.centralwidget)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(100, 0))
        self.label_9.setFont(font1)
        self.label_9.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.formLayout.setWidget(3, QFormLayout.LabelRole, self.label_9)

        self.lblMessage = QLabel(self.centralwidget)
        self.lblMessage.setObjectName(u"lblMessage")
        font4 = QFont()
        font4.setFamilies([u"Microsoft YaHei UI"])
        font4.setPointSize(11)
        font4.setBold(False)
        font4.setItalic(False)
        self.lblMessage.setFont(font4)
        self.lblMessage.setStyleSheet(u"font: 11pt \"Microsoft YaHei UI\"; color: rgb(255, 0, 0)")
        self.lblMessage.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)

        self.formLayout.setWidget(5, QFormLayout.FieldRole, self.lblMessage)

        self.boxMachine = QComboBox(self.centralwidget)
        self.boxMachine.addItem("")
        self.boxMachine.addItem("")
        self.boxMachine.setObjectName(u"boxMachine")
        self.boxMachine.setMaximumSize(QSize(200, 16777215))
        self.boxMachine.setFont(font3)

        self.formLayout.setWidget(3, QFormLayout.FieldRole, self.boxMachine)

        self.boxType = QComboBox(self.centralwidget)
        self.boxType.setObjectName(u"boxType")
        self.boxType.setMaximumSize(QSize(200, 16777215))
        self.boxType.setFont(font3)

        self.formLayout.setWidget(4, QFormLayout.FieldRole, self.boxType)


        self.horizontalLayout_2.addLayout(self.formLayout)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.HLine)
        self.line.setFrameShadow(QFrame.Sunken)

        self.verticalLayout.addWidget(self.line)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")

        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.btnPrint = QPushButton(self.centralwidget)
        self.btnPrint.setObjectName(u"btnPrint")
        self.btnPrint.setMinimumSize(QSize(120, 40))
        self.btnPrint.setMaximumSize(QSize(120, 40))
        self.btnPrint.setFont(font2)

        self.horizontalLayout_4.addWidget(self.btnPrint)

        self.btnExit = QPushButton(self.centralwidget)
        self.btnExit.setObjectName(u"btnExit")
        self.btnExit.setMinimumSize(QSize(120, 40))
        self.btnExit.setMaximumSize(QSize(120, 40))
        self.btnExit.setFont(font2)

        self.horizontalLayout_4.addWidget(self.btnExit)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"    \u5f53\u524d\u7528\u6237\uff1a", None))
        self.lblUserName.setText(QCoreApplication.translate("MainWindow", u"UserName", None))
        self.btnLogout.setText(QCoreApplication.translate("MainWindow", u"\u767b\u51fa", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u578b\u53f7\uff1a", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u5de5\u5355\uff1a", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"\u7c7b\u578b\uff1a", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"\u6d41\u7a0b\uff1a", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"\u673a\u578b\uff1a", None))
        self.lblMessage.setText(QCoreApplication.translate("MainWindow", u"\u9519\u8bef\u4fe1\u606f\uff01", None))
        self.boxMachine.setItemText(0, QCoreApplication.translate("MainWindow", u"\u65bd\u83ab", None))
        self.boxMachine.setItemText(1, QCoreApplication.translate("MainWindow", u"\u5927\u65cf", None))

        self.btnPrint.setText(QCoreApplication.translate("MainWindow", u"\u6253\u5370", None))
        self.btnExit.setText(QCoreApplication.translate("MainWindow", u"\u9000\u51fa", None))
    # retranslateUi

