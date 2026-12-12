# for => list

sayilar = [1,2,3,4,5,6,7,10,12]
isimler = ["ahmet", "yusuf", "kemal", "rüveyda"]
adsoyad = "YusufCaglar"

for x in sayilar:
    print(x)

for x in sayilar:
    print("Merhaba kardeş")

for isim in isimler:
    print(isim)

for i in adsoyad:
    print(i)

tuplem = [(1,2),(3,4),(5,6),(7,8)]

for x,y in tuplem: 
    print(x,y)

dictim = {"41": "Kocaeli", "81" : "Düzce" , "58" : "Sivas"}

for a in dictim:
    print(dictim[a])

for a in dictim.values():
    print(a)

for a in dictim.keys():
    print(a)

for a,b in dictim.items():
    print(a,b)

