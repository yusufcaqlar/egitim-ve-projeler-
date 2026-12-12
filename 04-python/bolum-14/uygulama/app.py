from methods import *

# sonuc = urunleriGetir(urunK)

# for i in sonuc:
#     print(f"{i['Isim ']} urunun fiyati {i['Fiyat ']} TL'dir")

# urun_ekle("Iphone 17", 90000)

# print(urunK)

for i in urunleriGetir(urunK):
    urunGuncelle(3, "Iphone 17", 90000)
    print([i["id"]], i["Isim "], i["Fiyat "])

