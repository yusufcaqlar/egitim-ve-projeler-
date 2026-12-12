import sys 
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

def window():
    app = QApplication(sys.argv)
    ekran = QDialog()

    #Buton 1 Düzenlemesi
    b1 = QPushButton(ekran)
    b1.setText("Başlat")
    b1.move(20,20)
    b1.clicked.connect(b1_tiklandi)

    #Buton 2 Düzenlenmesi
    b2 = QPushButton(ekran)
    b2.setText("Durdur")
    b2.move(200,20)
    b2.clicked.connect(b2_tiklandi)

    #Ekran Düzenlemesi
    ekran.setGeometry(200,200,500,100)
    ekran.setWindowTitle("Yusuf")
    ekran.show()
    sys.exit(app.exec_())


def b1_tiklandi():
    print("Birinci buton aktif")

def b2_tiklandi():
    print("İkinci buton tiklandi")


if __name__ == '__main__':
    window()

