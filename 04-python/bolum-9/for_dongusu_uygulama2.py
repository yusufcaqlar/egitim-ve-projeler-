urunler = [
    {"urunAdi" : "Hp Victus 1", "fiyat" : 32999},
    {"urunAdi" : "Lenovo Thinkpad", "fiyat" : 25499},
    {"urunAdi" : "Apple Macbook", "fiyat" : 49999},
    {"urunAdi" : "Huwaei Matebook", "fiyat" : 26999},
    {"urunAdi" : "Casper Nirvana", "fiyat" : 20000},
    {"urunAdi" : "Hp Victus 2", "fiyat" : 30000},
]

for urun in urunler:
    print(f"{urun['urunAdi']} marka ürünün fiyati {urun['fiyat']} Türk Lirasi")

toplam = 0

for a in urunler:
    toplam = toplam + a["fiyat"]
print(f"Urunler toplami: {toplam}")

for x in urunler:
    if (x["fiyat"] >= 25000) and (x["fiyat"] <= 40000):
        print(x)

kelime = input("Filterelemek istediğiniz kelimeyi giriiniz: ")
for i in urunler:
    if(i["urunAdi"].lower().find(kelime.lower()) > -1): # .find() komutu eğer bulamazsa -1 döndürür ama burdaki gibi > -1 girdiğimiz için bulduğunda o indexi döndürür, o zamanda if koşulu sağlanır
        print(i)

