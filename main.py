from PyQt5 import QtCore,QtGui,QtWidgets
import sys
from untitled import Ui_Form as scr
from db import Databeas
data = Databeas("employee.db")

class Window(QtWidgets.QWidget,scr):
    def __init__(self):
        QtWidgets.QWidget.__init__(self)
        self.setupUi(self)
        self.hidn.clicked.connect(self.short)
        self.see.clicked.connect(self.long)
        self.but_clear.clicked.connect(self.clear)
        self.but_add.clicked.connect(self.added)
        self.but_updat.clicked.connect(self.change)
        self.but_dell.clicked.connect(self.delete)
        self.table.setColumnWidth(0,20)
        self.table.setColumnWidth(1,150)
        self.table.setColumnWidth(2,150)
        self.table.setColumnWidth(3,70)
        self.table.setColumnWidth(4,50)
        self.table.setColumnWidth(5,150)
        self.table.setColumnWidth(6,100)
        self.table.setColumnWidth(7,100)
        self.num_row = len(data.fetch())+1
        self.table.setRowCount(self.num_row)
        self.rows_count = self.table.rowCount()
        self.display()
        if self.rows_count == 0 :
            self.table.setRowCount(1)
            self.table.setVerticalHeaderLabels([""])

        self.table.cellClicked.connect(self.value)




    def short(self):
        self.resize(300,200)

    def long(self):
        self.resize(1145,592)

    def clear(self):
        self.lineEdit_name.setText("")
        self.lineEdit_jop.setText("")
        self.lineEdit_gender.setText("")
        self.lineEdit_age.setText("")
        self.lineEdit_mail.setText("")
        self.lineEdit_phon.setText("")
        self.lineEdit_address.setText("")
    def added(self):
        name = self.lineEdit_name.text()
        jop = self.lineEdit_jop.text()
        gender = self.lineEdit_gender.text()
        age = self.lineEdit_age.text()
        mail = self.lineEdit_mail.text()
        phon = self.lineEdit_phon.text()
        address = self.lineEdit_address.text()
        if name == "" or jop == "" or gender == "" or age == "" or mail == "" or phon == "" or address == "":
            QtWidgets.QMessageBox.warning(self,"Invaled Values","Pleas Enter Full Values ")
        else:
            data.add(name,jop,gender,age,mail,phon,address)
            self.display()
            self.clear()
    def display (self):
        self.table.setItem(0,self.rows_count,QtWidgets.QTableWidgetItem(''))
        count = 0
        dat = data.fetch()
        for _ in range(self.rows_count):
            if self.table.item(0,self.rows_count).text() == "":
                for tup in dat:
                    for item in tup:
                        self.table.setItem(0,count,QtWidgets.QTableWidgetItem(str(item)))
                        count+=1
            else:
                continue
        self.num_row = len(data.fetch())+1
        self.table.setRowCount(self.num_row)
        lable_row = [""]*self.num_row
        self.table.setVerticalHeaderLabels(lable_row)
    def value(self,row,col):
        self.row_num = int(f'{row} {col}'.split()[0])
        try:
            
            self.lineEdit_name.setText(self.table.item(self.row_num,1).text())
            self.lineEdit_jop.setText(self.table.item(self.row_num,2).text())
            self.lineEdit_gender.setText(self.table.item(self.row_num,3).text())
            self.lineEdit_age.setText(self.table.item(self.row_num,4).text())
            self.lineEdit_mail.setText(self.table.item(self.row_num,5).text())
            self.lineEdit_phon.setText(self.table.item(self.row_num,6).text())
            self.lineEdit_address.setText(self.table.item(self.row_num,7).text())
        except:
            QtWidgets.QMessageBox.warning(self,"Values Error","The Items Row Is Emty")
    def change(self):
        name = self.lineEdit_name.text()
        jop = self.lineEdit_jop.text()
        gender = self.lineEdit_gender.text()
        age = self.lineEdit_age.text()
        mail = self.lineEdit_mail.text()
        phon = self.lineEdit_phon.text()
        address = self.lineEdit_address.text()
        if name == "" or jop == "" or gender == "" or age == "" or mail == "" or phon == "" or address == "":
            QtWidgets.QMessageBox.warning(self,"Invaled Values","Pleas Enter Full Values ")
        else:
            id = self.table.item(self.row_num,0).text()
            data.updat(id,name,jop,gender,age,mail,phon,address)
            self.display()
            self.clear()
    def delete(self):
        if self.lineEdit_name.text():
            id = self.table.item(self.row_num,0).text()
            data.dell(id)
            self.clear()
            self.table.removeRow(self.row_num)
            self.display()
        else:
            QtWidgets.QMessageBox.warning(self,"Invaled Values","Pleas Enter Full Values ")








app = QtCore.QCoreApplication.instance()
if app is None:
    app = QtWidgets.QApplication(sys.argv)

win = Window()
win.show()
sys.exit(app.exec_())