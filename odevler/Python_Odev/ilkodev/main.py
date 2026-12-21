import time
import json


def oku(dosyaAdi):
    with open(dosyaAdi, "r+", encoding="utf-8") as dosya: 
        # veri = dosya.read()
        veri = json.load(dosya)
    return set(veri["A"]), set(veri["B"]) ## A ve B verilerini => yeni setlere sönüştürür.
        # print(dosya_ismi)

def sure_olc(islem, A, B):
    baslangic = time.perf_counter()
    sonucum = islem(A, B)
    bitis = time.perf_counter()
    return sonucum, (bitis - baslangic)

def islemler(A, B):
    islemlerim = {
        "birlesim": lambda a, b: a | b, #Küme birleşim işareti
        "kesisim" : lambda a, b: a & b, #Küme kesişim işareti
        "Fark_A_B": lambda a, b: a - b,
        "Fark_B_A": lambda a, b: b - a,   
        "birlestirme" : lambda a, b: (a | b) | (a & b),
    }

    sonuclar = {}

    for ad, islem in islemlerim.items():
        sonuc, sure = sure_olc(islem, A, B)
        sonuclar[ad] = {
            "sonuc": sorted(sonuc),
            "sure_mikrosaniye": round(sure * 10000000, 2),
        }
    return sonuclar
    

def kaydet(dosyaAdi, sonuclar):
    with open(dosyaAdi, "w", encoding="utf-8") as f:
        json.dump(sonuclar, f, indent=4, ensure_ascii=False)

def main():

    try:
        A, B = oku("sayilar.json")
        # print(A)
        # print(B)

    except FileNotFoundError:
        print("Dosya bulunamadi.")
        return    

    except:
        print("daha bişey olmadi")

    sonuc = islemler(A, B)
    kaydet("sonuc.json", sonuc)
    print(f"{sonuc}lar (sonuc.json) dosyasina kaydedildi.")



if __name__ == "__main__":
    main()
