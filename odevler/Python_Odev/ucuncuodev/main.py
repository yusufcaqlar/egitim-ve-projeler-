import string
import time 
import re 
from collections import Counter

def enSikKelime(listeci):
    temiz = [k.strip(string.punctuation).lower() for k in listeci]
    temiz = [k for k in temiz if k] # Boş karakterleri atar ("") karakteri False döner İf False dönerse döngüden çıkılır
    kelimem, adet = Counter(temiz).most_common(2)[1]
    return kelimem, adet
    
def ortKelime(metin): 
    toplam = 0
    temiz = [k.strip(string.punctuation).lower() for k in metin]
    temiz = [k for k in temiz if k]
    for k in temiz:
        toplam = toplam + len(k)
    if len(temiz) == 0:
        return 0
    return toplam / len(temiz)

def kelimeSay(kelime, liste):
    listem = [k.strip(string.punctuation).lower() for k in liste] # Kelimelerin önündeki veya arkasındaki "," ya da "." ları temizler
    sayisi = listem.count(kelime.strip(string.punctuation).lower()) # Temize çekme 
    print (f"Aradiginiz {kelime} kelimesi '{sayisi}' kere geçmektedir")
    return sayisi

def kelimeDegisme(liste, kelime, yeniKelime):
    # liste2 = [k.strip(string.punctuation).lower() for k in liste] # Kelimelerin önündeki veya arkasındaki "," ya da "." ları temizler
    aranan = kelime.strip(string.punctuation).lower()
    yeniListe = []
    degisen = 0 
    for k in liste:
        if k.strip(string.punctuation).lower() == aranan:
            bas = k[:len(k) - len(k.lstrip(string.punctuation))]   # baştaki noktalama
            son = k[len(k.rstrip(string.punctuation)):]            # sondaki noktalama
            yeniListe.append(bas + yeniKelime + son)
            degisen += 1
        else:
            yeniListe.append(k)

    return yeniListe, degisen

def dosyaOkuma(dosyaAdi):

    try:
        with open(dosyaAdi, "r+", encoding="utf-8") as f: 
            veri = f.read()
            # print(veri)
            kelimeler = veri.split()
            # print(kelimeler) 

            enSon, cumleler, listem, kelimem, adet, ortUzunluk = kelimeAnaliz(kelimeler, veri)
            print(f"Kelimenin Analizi {enSon:.3f} sn sürdü")
            kelime = input("Aramak istediğiniz KELIMEYI giriniz: ")
            sayi = kelimeSay(kelime,kelimeler)
            if sayi != 0 and input("Degismek Ister Misiniz: (e/h): ").lower() == "e":
                degistirme = input("Yerine gelecek kelimeyi yaziniz: ")
                t = time.perf_counter()
                kelimeler, degisen = kelimeDegisme(kelimeler, kelime, degistirme)
                sureSonuc = time.perf_counter() - t
                print(f"{degisen} kelime degistirildi. Sure: {sureSonuc:.6f} sn")

                f.seek(0)                       #DosyaBasi
                f.truncate()                    #EskiyiSil
                f.write(" ".join(kelimeler))    #YeniMetin
        with open("operation_report.txt", "r+", encoding="utf-8") as dosya:
            dosya.write(
                f"Paragrafta {len(listem)} adet kelime ve {len(cumleler)} adet cumle bulunmaktadir\n"
                f"En çok bulunan kelime {kelimem}'dir ve tekrar sayisi {adet}'dir.\n"
                f"Ortalama kelime uzunluğu {ortUzunluk:.2f}'dir\n"
                f"Analiz {enSon:.6f} sn sürmüştür\n"
                f"{degisen} kelime degistirildi. Sure: {sureSonuc:.6f} sn"
            )
    except FileNotFoundError:
        print("Dosyayi bulamadik")
        return


def main():
    dosya = input("Görmek istediğiniz dosyanin ismini giriniz: ")
    dosyaOkuma(dosya)

def kelimeAnaliz(liste, metin):
    t = time.perf_counter()
    cumleler = [c for c in metin.split(".") if c.strip()]
    print(f"Verilen paragrafta {len(cumleler)} adet cümle bulumaktadir")

    listem = [k.strip(string.punctuation).lower() for k in liste]
    print(f"Verilen listede {len(listem)} kelime bulunmaktadir.")

    kelimem, adet = enSikKelime(listem)
    print(f"Verilen Listenin en çok tekrar eden kelimesei: {kelimem}'dir ve ({adet}) kere tekrar eder")

    ortUzunluk = ortKelime(listem)
    print (f"Ortalamam Kelime Uzunlugu: {ortUzunluk:.2f}")

    enSon = time.perf_counter() - t
    return enSon, cumleler, listem, kelimem, adet, ortUzunluk

if __name__ == "__main__":
    main()