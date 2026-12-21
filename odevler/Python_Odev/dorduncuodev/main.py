import time

BUYUK = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
KUCUK = "abcçdefgğhıijklmnoöprsştuüvyz"
SAYI = "12345"

def atbash_tablosu():
    tablo = {}
    for alf in (BUYUK, KUCUK):
        for harf,karsilik in zip(alf, reversed(alf)):
            tablo[harf] = karsilik
    return tablo

TABLO = atbash_tablosu()

def atbash(metin):
    return "".join(TABLO.get(k,k) for k in metin)

def dosya_okuma(isim):
    with open(isim, "r") as f:
        return f.read()

def dos_yazma(isim, veri):
    with open(isim, "w") as f:
        f.write(veri)

def islem_yap(giris, cikis):

    metin = dosya_okuma(giris)
    t = time.perf_counter()
    sonuc = atbash(metin)
    sure = time.perf_counter() - t

    dos_yazma(cikis, sonuc)
    return sure

def raporlama(rapor_isim, islem, giris, cikis, sure):
    satir = (
        f"İslem {islem} | Giris {giris}\n"
        f"Cikis {cikis} | Sure  {sure:.6f}sn\n"
    ) 
    with open(rapor_isim, "a") as f:
        f.write(satir)

def main():
    print("1- Sifreleme ")
    print("2- Sifre Cozme ")
    secim = input("Lütfen yapmak istediğiniz işlemi seçiniz: ").strip()
    if secim not in ("1","2"):
        print("Seçiminiz Hatali")
        return

    islem = "Sifreleme" if secim == "1" else "Sifre Cozme"
    giris = input("Giris Dosyasi: ").strip()
    cikis = input("Cikis Dosyasi: ").strip()

    try:
        sure = islem_yap(giris, cikis)
    except FileNotFoundError:
        print("Girilen Dosya Bulunamadi")
        return

    raporlama("operation_report.txt", islem, giris, cikis, sure)
    print(f"{islem} tamamlandi. Süre: {sure:.6f} sn")
    print("Rapor: operation_report.txt")


if __name__ == "__main__":
    main()
