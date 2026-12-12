devammi = "e"
ogrenciler = []

while (devammi != "h"):
    ogrenciNo = input("öğrenci no: ")
    ogrenciAdi = input("öğrenci Adi: ")
    ogrenciSoyad = input("öğrenci soyad: ")

    ogrenciler.append({
        "ogrenciNo" : ogrenciNo ,
        "ogrenciAdi" : ogrenciAdi , 
        "ogrenciSoyadi" : ogrenciSoyad
    })

    devammi = input("devam mi ? (e/h)")

for ogrenci in ogrenciler : 
    print(f"{ogrenci['ogrenciNo']} numaralı öğrencinin adi {ogrenci['ogrenciAdi']} {ogrenci['ogrenciSoyadi']} dir")

