ogrenciler = {
    101 : {
        "Ad" : "Yiğit",
        "Soyad" :  "Bilgi",
        "DogumYili" : 2010,
        "Notlar" : (40,80,90)
    },
    102 : {
        "Ad" : "Ada",
        "Soyad" :  "Bilgi",
        "DogumYili" : 2012,
        "Notlar" : (80,80,80)
    },
    103 : {
        "Ad" : "Çinar",
        "Soyad" :  "Turan",
        "DogumYili" : 2017,
        "Notlar" : (70,70,70)
    },
}


OgrenciNo = int(input("öğrenci no:  "))
ogrenci = ogrenciler[OgrenciNo]
ortalama = (ogrenci["Notlar"][0] + ogrenci["Notlar"][1] + ogrenci["Notlar"][2]) / 3

print(f"{OgrenciNo} numarali {ogrenci['Ad']} {ogrenci['Soyad']} isimindeki öğrencinin yaşi {2024 - ogrenci['DogumYili']} ve not ortalaması {ortalama}.")
