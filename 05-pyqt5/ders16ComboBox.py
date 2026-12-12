import sys 
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import * 
from PyQt5.QtCore import * 

class App(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setGeometry(10,10,400,500)
        self.setWindowTitle("Mustafamin Guucuk Dunyasi")
        combo = QComboBox(self)
        combo.addItem("BMW")
        combo.addItem("TOFAŞ")
        combo.addItem("HONDA")

        combo.move(50,50)

        self.label = QLabel(self)
        self.label.move (50,20)

        combo.activated[str].connect(self.degistirme)
        self.show()

    def degistirme(self, yazi):
        self.label.setText(yazi)
        self.label.adjustSize

if __name__ == "__main__":
    app = QApplication(sys.argv)
    uyg = App()
    sys.exit(app.exec_())
