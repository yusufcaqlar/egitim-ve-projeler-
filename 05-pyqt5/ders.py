import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import * 
from PyQt5.QtWidgets import *

# def window():
#     app = QApplication(sys.argv)
#     w = QWidget()
#     yazi = QLabel(w)
#     yazi.setText("MERHABA BİJİ")
#     w.setGeometry(100,100,200,50)
#     yazi.move(50,30)
#     w.setWindowTitle("PyQt5 Dersim")
#     w.show()
#     sys.exit(app.exec_())

class window(QWidget):
    def __init__(self, parent=None):
        super(window,self).__init__(parent)
        self.resize(200,50)
        self.setWindowTitle("PyQt5 Dersleri")
        self.yazi = QLabel(self)
        self.yazi.setText("Merhaba")
        font = QFont()
        font.setFamily('Arial')
        font.setPointSize(16)
        self.yazi.setFont(font)
        self.yazi.move(50,20)
        self.test = QToolBar

def main():
    app = QApplication(sys.argv)
    ekran = window()
    ekran.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()