import sys
from PyQt5.QtWidgets import * 
from PyQt5.QtCore import * 
from PyQt5.QtGui import * 

class App(QMainWindow):
    sayac = 0
    def __init__(self):
        super(App, self).__init__(parent=None)
        self.mdi = QMdiArea()
        self.setCentralWidget(self.mdi)
        ABar = self.menuBar()

        dosya = ABar.addMenu("Dosya")
        dosya.addAction("Yeni Pencere")
        dosya.addAction("Pencereleri Büyült")
        dosya.addAction("Pencereleri Küçült")
        dosya.triggered[QAction].connect(self.dosya_Action)


    def dosya_Action(self, a):
        print("Islem Yapildi")

        if a.text() == "Yeni Pencere":
            App.sayac += 1
            alt = QMdiSubWindow()
            alt.setWidget(QTextEdit())
            alt.setWindowTitle("Alt Pencere" + str(App.sayac))
            self.mdi.addSubWindow(alt)
            alt.show()

        elif a.text() == "Pencereleri Büyült":
            self.mdi.tileSubWindows()
           
        elif a.text() == "Pencereleri Küçült":
            self.mdi.cascadeSubWindows()


if __name__ == "__main__":
    uygulama = QApplication(sys.argv)
    basla = App()
    basla.show()
    sys.exit(uygulama.exec_())