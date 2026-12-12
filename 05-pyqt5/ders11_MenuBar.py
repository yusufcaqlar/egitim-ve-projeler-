import sys 
from PyQt5.QtGui import * 
from PyQt5.QtCore import * 
from PyQt5.QtWidgets import * 

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.baslik = "Merhabalar Ben Baslik"
        self.sol = 0 
        self.sag = 0
        self.en = 300
        self.boy = 400
        self.initUI()


    def initUI(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol, self.sag, self.en, self.boy)

        self.SayiGirdisi()
        self.YaziGirdisi()
        self.TercihGirdisi()
        self.show()


    def SayiGirdisi(self):
        sayi, okBasildi = QInputDialog.getInt(self, "Bir Sayi giriniz:", "Sayimiz: ", 20, 0, 100)
        if okBasildi:
            print(sayi)

    def TercihGirdisi(self):
        icerik = ("Mavi", "Sari", "Kirmizi")
        tercih, okBasildi = QInputDialog.getItem(self, "Get Item Fonksiyonu", "Rengini Sec: ", icerik, 0, False)

        if okBasildi:
            print(tercih + "huydur babba ")

    def YaziGirdisi(self):
        yazi, okBasildi = QInputDialog.getText(self, "Text Girme: ", "Adinizi Giriniz: ", QLineEdit.Normal, "isim")
        if okBasildi:
            print("Hosgeldiniz, " + yazi)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())