yemekTarifi = {
    "yemekAdi" :   "Musakka",
    "yemekTarifi" : "tarif açıklaması",
    "resim" :   "1.jpg"
}

# access items
sonuc = yemekTarifi["yemekTarifi"]
sonuc = yemekTarifi.get("yemekTarifi")
sonuc = yemekTarifi.keys() #Aanahtar kelimeler yazdırılır
sonuc = yemekTarifi.values() #Anahtar kelime sonucu yazılacaklar yazdırılır
sonuc = yemekTarifi.items() #Dictin elemanlarını liste haline getirir

# update items
yemekTarifi["yemekAdi"] = "Manti"
yemekTarifi.update({"yemekAdi" : "Manti"}) # .update ile dicti günceller ilk başta güncellencek key yazılır sonra da güncellenecek item yazılır
yemekTarifi.update({"yemekAdi2" : "Hingel"}) # eğer update edilecek key yoksa o zaman dicte yeni bir key ve item eklenir.

# delete items
yemekTarifi.pop("yemekAdi") # parantez içinde verilen keyi ve ona karşılık gelen itemı siler
yemekTarifi.popitem() # dicteki son key ve itemı siler
yemekTarifi.clear() # verilen dicteki tüm key ve itemları siler

# copy => 

sonuc = yemekTarifi


print(sonuc)
