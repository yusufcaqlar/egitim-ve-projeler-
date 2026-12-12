import sys 
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.title = "Tablo Dersi"
        self.sol = 20
        self.sağ = 20
        self.en  = 1920
        self.boy = 1080
        self.initUI() 


    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.sol, self.sağ, self.en, self.boy)
        self.tabloOlustur()

        #Tabloyu Yerleştirme
        self.arayuz = QVBoxLayout()
        self.arayuz.addWidget(self.tabloWidget)
        self.setLayout(self.arayuz)

        #Ekrana Getirme
        self.show()

    def tabloOlustur(self):
        self.tabloWidget = QTableWidget()
        self.tabloWidget.setRowCount(4)
        self.tabloWidget.setColumnCount(2)
        self.tabloWidget.setItem(0,0, QTableWidgetItem("No: 0,0"))
        self.tabloWidget.setItem(0,1, QTableWidgetItem("No: 0,1"))
        self.tabloWidget.setItem(0,2, QTableWidgetItem("No: 1,0"))
        self.tabloWidget.setItem(0,3, QTableWidgetItem("No: 1,1"))
        self.tabloWidget.setItem(0,4, QTableWidgetItem("No: 2,0"))
        self.tabloWidget.setItem(0,5, QTableWidgetItem("No: 2,1"))
        self.tabloWidget.setItem(0,6, QTableWidgetItem("No: 3,0"))
        self.tabloWidget.setItem(0,7, QTableWidgetItem("No: 3,1"))
        self.tabloWidget.move(0,0)


        #Tabloya Komut
        self.tabloWidget.doubleClicked.connect(self.tiklama)

    def tiklama(self):
        for tabloKonum in self.tabloWidget.selectedItems():
            print(tabloKonum.row(), tabloKonum.column(), tabloKonum.text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    goster = App()
    sys.exit(app.exec_())