
def ekle():
    isim = input("İsminizi Giriniz: ")
    soyisim = input("Soyisiminizi Giriniz: ")
    not1 = input("İlk notunuzu Giriniz: ")
    not2 = input("İkinci notunuzu Giriniz: ")
    not3 = input("Ucuncu notunuzu Giriniz: ")

    with open("uygulama", "a") as file:
        file.write(isim  + " " + soyisim + " " + not1 + " " + not2 + " " + not3+"\n")

def oku():
    with open("uygulama", "r") as file:
        for satir in file :
            print(satir)


def ortalama():
    with open("uygulama", "r") as file: 
        for satir in file: 
            print(not_hesap(satir))

def not_hesap(satir):
    satir =  satir[:-1]
    liste = satir.split(":")

    ogrenciAdi = liste[0]
    notlar = liste[1].split(",")

    not1 = int(notlar[0])
    not2 = int(notlar[1])
    not3 = int(notlar[2])

    ortalaman = (not1 + not2 + not3) / 3

    if ortalaman <= 50 and ortalaman > 0 :
        harf = "FF"

    elif ortalaman > 50 and ortalaman <= 85:
        harf = "CC"

    elif ortalaman >= 85 and ortalaman <= 100:
        harf = "AA"

    return f"{ogrenciAdi} : {harf} , {ortalaman}"

            
def kaydet():
    with open("uygulama", "r") as file:
        liste = []

        for satir in file :
            liste.append(not_hesap(satir))

        with open ("sonuclar", "w") as file2:
            file2.write(liste)
def cik():
    pass

while True: 
    print("Ortalama Hesaplama Menüsüne HoşGeldiniz")

    a = int(input("Yapmak İstediğiniz İşlemi Seçiniz:\n 1-Not Ekleme\n 2-Ortalamimi Göster\n 3-Notlarimi Kaydet\n 4-Çikiş"))

    if a == 1:
        ekle()

    elif a == 2:
        ortalama()

    elif a == 3:
        kaydet()

    elif a == 4:
        cik()


