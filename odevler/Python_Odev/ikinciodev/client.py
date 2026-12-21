import json
import sys

import zmq
from PyQt5.QtWidgets import (
    QApplication, QFormLayout, QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QMessageBox, QPushButton, QSpinBox, QTableWidget,
    QTableWidgetItem, QTabWidget, QVBoxLayout, QWidget,
)


SUNUCU_ADRESI = "tcp://localhost:5555"
ZAMAN_ASIMI_MS = 3000


class SunucuIstemcisi:
    """ZeroMQ REQ soketi ile sunucuya JSON istekleri gönderir."""

    def __init__(self):
        self.context = zmq.Context()
        self.socket = None
        self._baglan()

    def _baglan(self):
        if self.socket is not None: #!!
            self.socket.close(linger=0) 
        self.socket = self.context.socket(zmq.REQ)
        self.socket.setsockopt(zmq.RCVTIMEO, ZAMAN_ASIMI_MS)
        self.socket.setsockopt(zmq.SNDTIMEO, ZAMAN_ASIMI_MS)
        self.socket.connect(SUNUCU_ADRESI)

    def gonder(self, istek):
        try:
            self.socket.send(json.dumps(istek, ensure_ascii=False).encode("utf-8"))
            return json.loads(self.socket.recv().decode("utf-8"))
        except zmq.Again:
            # REQ soketi yanıt gelmeyince kilitlenir, yeniden oluşturulmalı
            self._baglan()
            return {"basarili": False, "mesaj": "Sunucuya ulaşılamadı.", "veri": []}


class KitapTablosu(QTableWidget):
    BASLIKLAR = ["ISBN", "Kitap Adı", "Yazar", "Adet"]

    def __init__(self):
        super().__init__(0, len(self.BASLIKLAR))
        self.setHorizontalHeaderLabels(self.BASLIKLAR)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

    def doldur(self, kitaplar):
        self.setRowCount(len(kitaplar)) #!!
        for satir, k in enumerate(kitaplar):
            degerler = [k["isbn"], k["ad"], k["yazar"], str(k["adet"])]
            for sutun, deger in enumerate(degerler):
                self.setItem(satir, sutun, QTableWidgetItem(deger))


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(800, 520)
        self.sunucu = SunucuIstemcisi()

        sekmeler = QTabWidget()
        sekmeler.addTab(self._liste_sekmesi(), "Listele / Ara")
        sekmeler.addTab(self._ekle_sekmesi(), "Kitap Ekle")
        sekmeler.addTab(self._odunc_sekmesi(), "Ödünç Al / İade Et")
        self.setCentralWidget(sekmeler)

        self.durum = self.statusBar()
        self.listele()

    # ---------- ortak yardımcılar ----------
    def istek_gonder(self, istek):
        yanit = self.sunucu.gonder(istek)
        if yanit["basarili"]:
            self.durum.showMessage(yanit["mesaj"], 5000)
        else:
            QMessageBox.warning(self, "Hata", yanit["mesaj"])
        return yanit

    # ---------- Listele / Ara sekmesi ----------
    def _liste_sekmesi(self):
        sayfa = QWidget()
        duzen = QVBoxLayout(sayfa)

        ust = QHBoxLayout()
        self.arama_kutusu = QLineEdit()
        self.arama_kutusu.setPlaceholderText("Kitap adı veya yazar ara...")
        self.arama_kutusu.returnPressed.connect(self.ara)
        ara_btn = QPushButton("Ara")

        mesaj = QPushButton("Toplam Kitap Sayisi")
        mesaj.clicked.connect(self.toplamkitap)
        ust.addWidget(mesaj)

        ara_btn.clicked.connect(self.ara)
        tumu_btn = QPushButton("Tümünü Listele")
        tumu_btn.clicked.connect(self.listele)
        ust.addWidget(self.arama_kutusu)
        ust.addWidget(ara_btn)
        ust.addWidget(tumu_btn)

        self.tablo = KitapTablosu()
        duzen.addLayout(ust)
        duzen.addWidget(self.tablo)
        return sayfa

    def listele(self):
        yanit = self.istek_gonder({"islem": "listele"})
        if yanit["basarili"]:
            self.tablo.doldur(yanit["veri"])

    def ara(self):
        yanit = self.istek_gonder({"islem": "ara", "sorgu": self.arama_kutusu.text()})
        if yanit["basarili"]:
            self.tablo.doldur(yanit["veri"])

    # ---------- Kitap Ekle sekmesi ----------
    def _ekle_sekmesi(self):
        sayfa = QWidget()
        form = QFormLayout(sayfa)

        self.ekle_ad = QLineEdit()
        self.ekle_yazar = QLineEdit()
        self.ekle_isbn = QLineEdit()
        self.ekle_adet = QSpinBox()
        self.ekle_adet.setRange(1, 9999)

        form.addRow("Kitap Adı:", self.ekle_ad)
        form.addRow("Yazar:", self.ekle_yazar)
        form.addRow("ISBN:", self.ekle_isbn)
        form.addRow("Adet:", self.ekle_adet)

        btn = QPushButton("Kitabı Ekle")
        btn.clicked.connect(self.kitap_ekle)
        form.addRow(btn)
        return sayfa

    def kitap_ekle(self):
        yanit = self.istek_gonder({
            "islem": "ekle",
            "ad": self.ekle_ad.text(),
            "yazar": self.ekle_yazar.text(),
            "isbn": self.ekle_isbn.text(),
            "adet": self.ekle_adet.value(),
        })
        if yanit["basarili"]:
            QMessageBox.information(self, "Başarılı", yanit["mesaj"])
            for alan in (self.ekle_ad, self.ekle_yazar, self.ekle_isbn):
                alan.clear()
            self.ekle_adet.setValue(1)
            self.listele()

    # ---------- Ödünç / İade sekmesi ----------
    def _odunc_sekmesi(self):
        sayfa = QWidget()
        form = QFormLayout(sayfa)

        self.odunc_isbn = QLineEdit()
        self.odunc_uye = QLineEdit()
        form.addRow("ISBN:", self.odunc_isbn)
        form.addRow("Üye Adı:", self.odunc_uye)

        butonlar = QHBoxLayout()
        odunc_btn = QPushButton("Ödünç Al")
        odunc_btn.clicked.connect(lambda: self.odunc_islem("odunc_al"))
        iade_btn = QPushButton("İade Et")
        iade_btn.clicked.connect(lambda: self.odunc_islem("iade_et"))
        butonlar.addWidget(odunc_btn)
        butonlar.addWidget(iade_btn)
        form.addRow(butonlar)

        form.addRow(QLabel("İpucu: ISBN'yi 'Listele / Ara' sekmesindeki tablodan kopyalayabilirsiniz."))
        return sayfa

    def odunc_islem(self, islem):
        yanit = self.istek_gonder({
            "islem": islem,
            "isbn": self.odunc_isbn.text(),
            "uye": self.odunc_uye.text(),
        })
        if yanit["basarili"]:
            QMessageBox.information(self, "Başarılı", yanit["mesaj"])
            self.listele()


if __name__ == "__main__":
    uygulama = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(uygulama.exec_())
