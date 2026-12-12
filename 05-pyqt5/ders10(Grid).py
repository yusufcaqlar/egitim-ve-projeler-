import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import * 
from PyQt5.QtWidgets import * 

class App(QDialog):
    def __init__(self):
        super().__init__()
        self.baslik = "PyQt5 Dersi"
        self.sol = 0 
        self.sag = 0
        self.en = 300
        self.boy = 400

        self.initUI()

    def initUI(self):

        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol, self.sag, self.en, self.boy)

        self.GridOlustur()
        self.YatayDuzen()

        ekranArayuz = QVBoxLayout()
        ekranArayuz.addWidget(self.gridKumesi)
        ekranArayuz.addWidget(self.yatayduzen)
        self.setLayout(ekranArayuz)
        self.show()


    def GridOlustur(self):
        self.gridKumesi = QGroupBox("Grid Kutular")
        arayuz = QGridLayout()

        arayuz.addWidget(QPushButton("1"), 0,0)
        arayuz.addWidget(QPushButton("2"), 0,1)
        arayuz.addWidget(QPushButton("3"), 0,2)
        arayuz.addWidget(QPushButton("4"), 1,0)
        arayuz.addWidget(QPushButton("5"), 1,1)
        arayuz.addWidget(QPushButton("6"), 1,2)
        arayuz.addWidget(QPushButton("7"), 2,0)
        arayuz.addWidget(QPushButton("8"), 2,1)
        arayuz.addWidget(QPushButton("9"), 2,2)
        arayuz.addWidget(QPushButton("0"), 3,1)
        arayuz.setColumnStretch(1,2) #(x,y) x sutunu belirtir y de hangi oranda uzayacaigini söyler 
        arayuz.setColumnStretch(2,4)

        self.gridKumesi.setLayout(arayuz)

    def YatayDuzen(self):
        self.yatayduzen = QGroupBox("Sevilen Renklerimiz")

        arayuz2 = QHBoxLayout()
        buttonmavi = QPushButton("Mavi")
        buttonmavi.clicked.connect(self.tikla_mavi)
        arayuz2.addWidget(buttonmavi)
        self.yatayduzen.setLayout(arayuz2)

        buttonkirmizi = QPushButton("Kirmizi")
        buttonkirmizi.clicked.connect(self.tikla_kirmizi)
        arayuz2.addWidget(buttonkirmizi)
        self.yatayduzen.setLayout(arayuz2)

        buttonsari = QPushButton("Sari")
        buttonsari.clicked.connect(self.tikla_sari)
        arayuz2.addWidget(buttonsari)
        self.yatayduzen.setLayout(arayuz2)

    def tikla_mavi(self):
        print("Mavinin babasi")

    def tikla_kirmizi(self):
        print("Kirmizi babasi")

    def tikla_sari(self):
        print("Sari babasi")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_()) 