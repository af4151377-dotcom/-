from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(1145, 592)
        Form.setMaximumSize(QtCore.QSize(1145, 592))
        icon = QtGui.QIcon("icon.ico")
        Form.setWindowIcon(icon)
        Form.setStyleSheet("background:#2980B9")
        self.gridLayout_2 = QtWidgets.QGridLayout(Form)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.horizontalWidget = QtWidgets.QWidget(Form)
        self.horizontalWidget.setMaximumSize(QtCore.QSize(286, 60))
        self.horizontalWidget.setStyleSheet("background:#1F618D")
        self.horizontalWidget.setObjectName("horizontalWidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.horizontalWidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.titel = QtWidgets.QLabel(self.horizontalWidget)
        self.titel.setStyleSheet("font: 75 14pt \"MS Shell Dlg 2\";\n"
"color:white;")
        self.titel.setObjectName("titel")
        self.horizontalLayout.addWidget(self.titel)
        self.hidn = QtWidgets.QPushButton(self.horizontalWidget)
        self.hidn.setMaximumSize(QtCore.QSize(40, 20))
        self.hidn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.hidn.setStyleSheet("background:#BDC3C7")
        self.hidn.setObjectName("hidn")
        self.horizontalLayout.addWidget(self.hidn)
        self.see = QtWidgets.QPushButton(self.horizontalWidget)
        self.see.setMaximumSize(QtCore.QSize(40, 20))
        self.see.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.see.setStyleSheet("background:#BDC3C7;")
        self.see.setObjectName("Show")
        self.horizontalLayout.addWidget(self.see)
        self.gridLayout.addWidget(self.horizontalWidget, 0, 0, 1, 3)
        self.but_add = QtWidgets.QPushButton(Form)
        self.but_add.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.but_add.setStyleSheet("QPushButton {\n"
"  font-size:15px;\n"
"  font-family:Arial;\n"
"  width:140px;\n"
"  height:50px;\n"
"  border-width:1px;\n"
"  color:#ffffff;\n"
"  border-color:#124d77;\n"
"  border-top-left-radius:3px;\n"
"  border-top-right-radius:3px;\n"
"  border-bottom-left-radius:3px;\n"
"  border-bottom-right-radius:3px;\n"
"  background:#1ABC9C;\n"
"}\n"
"\n"
".QPushButton:hover {\n"
"  background:#A3E4D7\n"
"}\n"
"              \n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.but_add.setObjectName("but_add")
        self.gridLayout.addWidget(self.but_add, 8, 0, 1, 2)
        self.label_address = QtWidgets.QLabel(Form)
        self.label_address.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"color:white")
        self.label_address.setObjectName("label_address")
        self.gridLayout.addWidget(self.label_address, 7, 0, 1, 1)
        self.lineEdit_address = QtWidgets.QLineEdit(Form)
        self.lineEdit_address.setStyleSheet("background:white;\n"
"font: 12pt \"MS Shell Dlg 2\";")
        self.lineEdit_address.setObjectName("lineEdit_address")
        self.gridLayout.addWidget(self.lineEdit_address, 7, 1, 1, 2)
        self.but_clear = QtWidgets.QPushButton(Form)
        self.but_clear.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.but_clear.setStyleSheet("QPushButton {\n"
"  font-size:15px;\n"
"  font-family:Arial;\n"
"  width:140px;\n"
"  height:50px;\n"
"  border-width:1px;\n"
"  color:#ffffff;\n"
"  border-color:#124d77;\n"
"  border-top-left-radius:3px;\n"
"  border-top-right-radius:3px;\n"
"  border-bottom-left-radius:3px;\n"
"  border-bottom-right-radius:3px;\n"
"  background:#F1C40F;\n"
"}\n"
"\n"
".QPushButton:hover {\n"
"  background: #F7DC6F\n"
"}\n"
"              \n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.but_clear.setObjectName("but_clear")
        self.gridLayout.addWidget(self.but_clear, 9, 2, 1, 1)
        self.imge = QtWidgets.QLabel(Form)
        self.imge.setPixmap(QtGui.QPixmap("jop.png"))
        self.imge.setObjectName("imge")
        self.gridLayout.addWidget(self.imge, 10, 0, 1, 3)
        self.but_dell = QtWidgets.QPushButton(Form)
        self.but_dell.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.but_dell.setStyleSheet("QPushButton {\n"
"  font-size:15px;\n"
"  font-family:Arial;\n"
"  width:140px;\n"
"  height:50px;\n"
"  border-width:1px;\n"
"  color:#ffffff;\n"
"  border-color:#124d77;\n"
"  border-top-left-radius:3px;\n"
"  border-top-right-radius:3px;\n"
"  border-bottom-left-radius:3px;\n"
"  border-bottom-right-radius:3px;\n"
"  background:#EC7063;\n"
"}\n"
"\n"
".QPushButton:hover {\n"
"  background: #F5B7B1\n"
"}\n"
"              \n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.but_dell.setObjectName("but_dell")
        self.gridLayout.addWidget(self.but_dell, 8, 2, 1, 1)
        self.but_updat = QtWidgets.QPushButton(Form)
        self.but_updat.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.but_updat.setStyleSheet("QPushButton {\n"
"  font-size:15px;\n"
"  font-family:Arial;\n"
"  width:140px;\n"
"  height:50px;\n"
"  border-width:1px;\n"
"  color:#ffffff;\n"
"  border-color:#124d77;\n"
"  border-top-left-radius:3px;\n"
"  border-top-right-radius:3px;\n"
"  border-bottom-left-radius:3px;\n"
"  border-bottom-right-radius:3px;\n"
"  background:#DC7633;\n"
"}\n"
"\n"
".QPushButton:hover {\n"
"  background: #EDBB99\n"
"}\n"
"              \n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.but_updat.setObjectName("but_updat")
        self.gridLayout.addWidget(self.but_updat, 9, 0, 1, 2)
        self.label_jop = QtWidgets.QLabel(Form)
        self.label_jop.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"color:white")
        self.label_jop.setObjectName("label_jop")
        self.gridLayout.addWidget(self.label_jop, 2, 0, 1, 1)
        self.lineEdit_name = QtWidgets.QLineEdit(Form)
        self.lineEdit_name.setStyleSheet("background:white;\n"
"font: 12pt \"MS Shell Dlg 2\";")
        self.lineEdit_name.setObjectName("lineEdit_name")
        self.gridLayout.addWidget(self.lineEdit_name, 1, 1, 1, 2)
        self.label_name = QtWidgets.QLabel(Form)
        self.label_name.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"color:white")
        self.label_name.setObjectName("label_name")
        self.gridLayout.addWidget(self.label_name, 1, 0, 1, 1)
        self.lineEdit_gender = QtWidgets.QLineEdit(Form)
        self.lineEdit_gender.setStyleSheet("background:white;\n"
"font: 12pt \"MS Shell Dlg 2\";")
        self.lineEdit_gender.setObjectName("lineEdit_gender")
        self.gridLayout.addWidget(self.lineEdit_gender, 3, 1, 1, 2)
        self.label_gender = QtWidgets.QLabel(Form)
        self.label_gender.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"color:white")
        self.label_gender.setObjectName("label_gender")
        self.gridLayout.addWidget(self.label_gender, 3, 0, 1, 1)
        self.label_age = QtWidgets.QLabel(Form)
        self.label_age.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"color:white")
        self.label_age.setObjectName("label_age")
        self.gridLayout.addWidget(self.label_age, 4, 0, 1, 1)
        self.lineEdit_jop = QtWidgets.QLineEdit(Form)
        self.lineEdit_jop.setStyleSheet("background:white;\n"
"font: 12pt \"MS Shell Dlg 2\";")
        self.lineEdit_jop.setObjectName("lineEdit_jop")
        self.gridLayout.addWidget(self.lineEdit_jop, 2, 1, 1, 2)
        self.label_mail = QtWidgets.QLabel(Form)
        self.label_mail.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"color:white")
        self.label_mail.setObjectName("label_mail")
        self.gridLayout.addWidget(self.label_mail, 5, 0, 1, 1)
        self.lineEdit_age = QtWidgets.QLineEdit(Form)
        self.lineEdit_age.setStyleSheet("background:white;\n"
"font: 12pt \"MS Shell Dlg 2\";")
        self.lineEdit_age.setObjectName("lineEdit_age")
        self.gridLayout.addWidget(self.lineEdit_age, 4, 1, 1, 2)
        self.lineEdit_mail = QtWidgets.QLineEdit(Form)
        self.lineEdit_mail.setStyleSheet("background:white;\n"
"font: 12pt \"MS Shell Dlg 2\";")
        self.lineEdit_mail.setObjectName("lineEdit_mail")
        self.gridLayout.addWidget(self.lineEdit_mail, 5, 1, 1, 2)
        self.lineEdit_phon = QtWidgets.QLineEdit(Form)
        self.lineEdit_phon.setStyleSheet("background:white;\n"
"font: 12pt \"MS Shell Dlg 2\";")
        self.lineEdit_phon.setObjectName("lineEdit_phon")
        self.gridLayout.addWidget(self.lineEdit_phon, 6, 1, 1, 2)
        self.label_phon = QtWidgets.QLabel(Form)
        self.label_phon.setStyleSheet("font: 75 12pt \"MS Shell Dlg 2\";\n"
"color:white")
        self.label_phon.setObjectName("label_phon")
        self.gridLayout.addWidget(self.label_phon, 6, 0, 1, 1)
        self.table = QtWidgets.QTableWidget(Form)
        self.table.setMinimumSize(QtCore.QSize(0, 0))
        self.table.setMaximumSize(QtCore.QSize(1125, 572))
        self.table.setStyleSheet("background:white;")
        self.table.setObjectName("table")
        self.table.setColumnCount(8)
        self.table.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        font = QtGui.QFont()
        font.setPointSize(11)
        item.setFont(font)
        self.table.setHorizontalHeaderItem(7, item)
        self.gridLayout.addWidget(self.table, 0, 3, 11, 1)
        self.gridLayout_2.addLayout(self.gridLayout, 0, 0, 1, 1)

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Employee Company"))
        self.titel.setText(_translate("Form", "Employee Company"))
        self.hidn.setToolTip(_translate("Form", "Heding Table"))
        self.hidn.setText(_translate("Form", "Hidn"))
        self.see.setToolTip(_translate("Form", "Show Table"))
        self.see.setText(_translate("Form", "Show"))
        self.but_add.setToolTip(_translate("Form", "Add Employee"))
        self.but_add.setText(_translate("Form", "Add Datalist"))
        self.label_address.setText(_translate("Form", "Address"))
        self.but_clear.setToolTip(_translate("Form", "Clear Fields"))
        self.but_clear.setText(_translate("Form", "Clear Input"))
        self.but_dell.setToolTip(_translate("Form", "Delet Employee"))
        self.but_dell.setText(_translate("Form", "Del Datalist"))
        self.but_updat.setToolTip(_translate("Form", "Change Data"))
        self.but_updat.setText(_translate("Form", "Updat Data"))
        self.label_jop.setText(_translate("Form", "Jop"))
        self.label_name.setText(_translate("Form", "Name"))
        self.label_gender.setText(_translate("Form", "Gender"))
        self.label_age.setText(_translate("Form", "Age"))
        self.label_mail.setText(_translate("Form", "Email"))
        self.label_phon.setText(_translate("Form", "Mobail"))
        
        item = self.table.horizontalHeaderItem(0)
        item.setText(_translate("Form", "ID"))
        
        item = self.table.horizontalHeaderItem(1)
        item.setText(_translate("Form", "Name"))
        item = self.table.horizontalHeaderItem(2)
        item.setText(_translate("Form", "Jop"))
        item = self.table.horizontalHeaderItem(3)
        item.setText(_translate("Form", "Gender"))
        item = self.table.horizontalHeaderItem(4)
        item.setText(_translate("Form", "Age"))
        item = self.table.horizontalHeaderItem(5)
        item.setText(_translate("Form", "Email"))
        item = self.table.horizontalHeaderItem(6)
        item.setText(_translate("Form", "Mobil"))
        item = self.table.horizontalHeaderItem(7)
        item.setText(_translate("Form", "Address"))

