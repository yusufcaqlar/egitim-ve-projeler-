import string
import time 
import re 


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
    with open(dosyaAdi, "r+", encoding="utf-8") as f:
        veri = f.read()
        # print(veri)
        kelimeler = veri.split()
        print(kelimeler) 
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



def main():
    dosya = input("Görmek istediğiniz dosyanin ismini giriniz: ")
    dosyaOkuma(dosya)


if __name__ == "__main__":
    main()