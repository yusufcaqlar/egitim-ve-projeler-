import json
import os
from datetime import datetime

import zmq

PORT = 5555
VERI_DOSYASI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ornek.json")


# ---------- JSON dosya yönetimi ----------
def veri_oku():
    if not os.path.exists(VERI_DOSYASI):
        return {"kitaplar": [], "oduncler": []}
    with open(VERI_DOSYASI, "r", encoding="utf-8") as f:
        return json.load(f)


def veri_yaz(veri):
    with open(VERI_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)


# ---------- Yanıt yardımcıları ----------
def basarili(mesaj, veri=None):
    return {"basarili": True, "mesaj": mesaj, "veri": veri if veri is not None else []}


def hata(mesaj):
    return {"basarili": False, "mesaj": mesaj, "veri": []}


def kitap_bul(veri, isbn):
    for kitap in veri["kitaplar"]:
        if kitap["isbn"] == isbn:
            return kitap
    return None


# ---------- İşlemler ----------
def listele(istek):
    veri = veri_oku()
    return basarili(f"{len(veri['kitaplar'])} kitap listelendi.", veri["kitaplar"])


def ara(istek):
    sorgu = str(istek.get("sorgu", "")).strip().casefold()
    if not sorgu:
        return hata("Arama metni boş olamaz.")
    veri = veri_oku()
    sonuc = [
        k for k in veri["kitaplar"]
        if sorgu in k["ad"].casefold() or sorgu in k["yazar"].casefold()
    ]
    if not sonuc:
        return basarili("Eşleşen kitap bulunamadı.", [])
    return basarili(f"{len(sonuc)} kitap bulundu.", sonuc)


def ekle(istek):
    ad = str(istek.get("ad", "")).strip()
    yazar = str(istek.get("yazar", "")).strip()
    isbn = str(istek.get("isbn", "")).strip()

    if not ad or not yazar or not isbn:
        return hata("Kitap adı, yazar ve ISBN boş olamaz.")
    try:
        adet = int(istek.get("adet"))
    except (TypeError, ValueError):
        return hata("Adet bir tam sayı olmalıdır.")
    if adet <= 0:
        return hata("Adet 0'dan büyük olmalıdır.")

    veri = veri_oku()
    if kitap_bul(veri, isbn):
        return hata("Bu ISBN ile kayıtlı bir kitap zaten var.")

    kitap = {"isbn": isbn, "ad": ad, "yazar": yazar, "adet": adet}
    veri["kitaplar"].append(kitap)
    veri_yaz(veri)
    return basarili("Kitap eklendi.", [kitap])


def odunc_al(istek):
    isbn = str(istek.get("isbn", "")).strip()
    uye = str(istek.get("uye", "")).strip()
    if not isbn or not uye:
        return hata("ISBN ve üye adı boş olamaz.")

    veri = veri_oku()
    kitap = kitap_bul(veri, isbn)
    if kitap is None:
        return hata("Bu ISBN ile kayıtlı kitap bulunamadı.")
    if kitap["adet"] <= 0:
        return hata("Kitabın stoğu tükenmiş, ödünç verilemez.")
    for kayit in veri["oduncler"]:
        if kayit["isbn"] == isbn and kayit["uye"].casefold() == uye.casefold():
            return hata("Bu üye bu kitabı zaten ödünç almış.")

    kitap["adet"] -= 1
    veri["oduncler"].append({
        "isbn": isbn,
        "uye": uye,
        "tarih": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    veri_yaz(veri)
    return basarili("Kitap ödünç verildi.", [kitap])


def iade_et(istek):
    isbn = str(istek.get("isbn", "")).strip()
    uye = str(istek.get("uye", "")).strip()
    if not isbn or not uye:
        return hata("ISBN ve üye adı boş olamaz.")

    veri = veri_oku()
    kitap = kitap_bul(veri, isbn)
    if kitap is None:
        return hata("Bu ISBN ile kayıtlı kitap bulunamadı.")

    for kayit in veri["oduncler"]:
        if kayit["isbn"] == isbn and kayit["uye"].casefold() == uye.casefold():
            veri["oduncler"].remove(kayit)
            kitap["adet"] += 1
            veri_yaz(veri)
            return basarili("Kitap iade edildi.", [kitap])
    return hata("Bu üye adına bu kitap için ödünç kaydı bulunamadı.")


ISLEMLER = {
    "listele": listele,
    "ara": ara,
    "ekle": ekle,
    "odunc_al": odunc_al,
    "iade_et": iade_et,
}


def istek_isle(ham):
    try:
        istek = json.loads(ham)
    except json.JSONDecodeError:
        return hata("Geçersiz JSON formatı.")
    if not isinstance(istek, dict):
        return hata("İstek bir JSON nesnesi olmalıdır.")

    islem = ISLEMLER.get(istek.get("islem"))
    if islem is None:
        return hata(f"Bilinmeyen işlem: {istek.get('islem')}")
    try:
        return islem(istek)
    except Exception as e:  # sunucu hiçbir durumda çökmemeli
        return hata(f"Sunucu hatası: {e}")


def main():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind(f"tcp://*:{PORT}")
    print(f"Sunucu {PORT} portunda dinliyor... (Çıkış: Ctrl+C)")

    try:
        while True:
            ham = socket.recv().decode("utf-8")
            print("İstek:", ham)
            yanit = istek_isle(ham)
            socket.send(json.dumps(yanit, ensure_ascii=False).encode("utf-8"))
    except KeyboardInterrupt:
        print("\nSunucu kapatılıyor.")
    finally:
        socket.close()
        context.term()


if __name__ == "__main__":
    main()
