import sys
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import *
from PyQt5.QtCore import *

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.title = "Selamlar"
        self.sol = 0 
        self.sag = 0
        self.ust = 0
        self.en = 300
        self.boy = 200
        self.setWindowTitle(self.title)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)

        self.tab_app = Tablar(self)
        self.setCentralWidget(self.tab_app)
        self.show()  


class Tablar(QWidget):
    def __init__(self, temel):
        super(QWidget, self).__init__(temel)
        self.arayuz = QVBoxLayout()

        #Tablar oluşturma 
        self.tablar = QTabWidget()
        self.tab1 = QWidget()
        self.tab2 = QWidget()
        self.tablar.resize(300,200)

        #Tablar isimlendirme
        self.tablar.addTab(self.tab1, "TAB1")
        self.tablar.addTab(self.tab2, "TAB2")

        #Tab1 İçerik
        self.tab1.arayuz = QVBoxLayout(self.tab1)
        self.buttontab1 = QPushButton("Tiklamaaa")
        self.tab1.arayuz.addWidget(self.buttontab1)
        self.buttontab1.clicked.connect(self.tiklama1)

        #Tab2 İçerik
        self.tab2.arayuz = QVBoxLayout(self.tab2)
        self.buttontab2 = QPushButton("Tiklamaaa")
        self.tab2.arayuz.addWidget(self.buttontab2)
        self.buttontab2.clicked.connect(self.tiklama2)

        #Tablara Widget Ekleme 
        self.arayuz.addWidget(self.tablar)
        self.setLayout(self.arayuz)

    def tiklama1(self):
        print("TAB1 ait butonusuuun")

    
    def tiklama2(self):
        print("TAB2 ait butonusuuun")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    goster = App()
    sys.exit(app.exec_())


# import sys
# from PyQt5.QtWidgets import * 
# from PyQt5.QtGui import *
# from PyQt5.QtCore import *

# class App(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.title = "Selamlar"
#         self.sol = 0 
#         self.sag = 0
#         self.ust = 0
#         self.en = 300
#         self.boy = 200
#         self.setWindowTitle(self.title)
#         self.setGeometry(self.sol, self.ust, self.en, self.boy)

#         self.tab_app = Tablar(self)
#         self.setCentralWidget(self.tab_app)
#         self.show()  


# class Tablar(QWidget):
#     def __init__(self, temel):
#         super().__init__(temel)
#         self.arayuz = QVBoxLayout()

#         #Tablar oluşturma 
#         self.tablar = QTabWidget()
#         self.tab1 = QWidget()
#         self.tab2 = QWidget()
#         self.tablar.resize(300,200)

#         #Tablar isimlendirme
#         self.tablar.addTab(self.tab1, "TAB1")
#         self.tablar.addTab(self.tab2, "TAB2")

#         #Tab1 İçerik
#         self.tab1.arayuz = QVBoxLayout(self.tab1)
#         self.buttontab1 = QPushButton("Tiklamaaa")
#         self.tab1.arayuz.addWidget(self.buttontab1)
#         self.buttontab1.clicked.connect(self.tiklama1)

#         #Tab2 İçerik
#         self.tab2.arayuz = QVBoxLayout(self.tab2)
#         self.buttontab2 = QPushButton("Tiklamaaa")
#         self.tab2.arayuz.addWidget(self.buttontab2)
#         self.buttontab2.clicked.connect(self.tiklama2)

#         #Tablara Widget Ekleme 
#         self.arayuz.addWidget(self.tablar)
#         self.setLayout(self.arayuz)

#     def tiklama1(self):
#         print("TAB1 ait butonusuuun")

    
#     def tiklama2(self):
#         print("TAB2 ait butonusuuun")


# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     goster = App()
#     sys.exit(app.exec_())