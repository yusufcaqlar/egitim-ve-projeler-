import sys
from PyQt5.QtGui import *
from PyQt5.QtWidgets import * 
from PyQt5.QtCore import * 

def ekran():
    app = QApplication(sys.argv)
    w = QWidget()
    w.setWindowTitle("PyQt5 Ders 8")
    w.setGeometry(0,0,300,400)

    # Ana Ekran Buton Düzeni
    button1 = QPushButton(w)
    button1.setText("Bilgilendirme")
    button1.move(100,50)
    button1.clicked.connect(bilgilendirme) 

    w.show()
    sys.exit(app.exec_())


def bilgilendirme():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Information)

    msg.setText("BU BİR BİLGİLENDİRME MESAJIDIR")
    msg.setInformativeText("BU bir ek bilgilendirmedir")
    msg.setWindowTitle("Bilgilendirme Kutusu")
    msg.setDetailedText("Detaylar bunlar cano")
    msg.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
    msg.show()
    cikis = msg.exec_()

if __name__ == "__main__":
    ekran()