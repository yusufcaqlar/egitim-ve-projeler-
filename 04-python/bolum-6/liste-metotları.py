sayilar = [1,6,8,30,31]
isimler = ["Ali", "Veli", "Ayşe", "Fatma", "Ahmet", "Yusuf"]

sonuc = min(sayilar)
sonuc = min(isimler)

sonuc = max(sayilar)
sonuc = max(isimler)

sayilar.append(81)
isimler.append("Zeynep")

sayilar.insert(2, 15)
isimler.insert(len(isimler), "Rayan")

sayilar.pop() #Parantez içine herhangi bir değer girmezsek listenin sonundaki değeri siler
sayilar.pop(3) #Verdiğimiz değerdeki elemanı siler

isimler.remove("Ali") #Verdiğimiz elemanı siler

sayilar.sort() # Lİsteyi küçükten-büyüğe ya da alfabetik olarak sıralar
isimler.reverse() # Listeyi Ters çevirir

tekrarlanan = sayilar.count(4) # Verilen ifadeden kaç tane olduğunu söyler 

print(sayilar)
print(isimler)

print(sonuc)