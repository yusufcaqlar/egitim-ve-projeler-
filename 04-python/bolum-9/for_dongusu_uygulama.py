sayilar = [3,5,6,2,12,32,45]

toplam = 0
for i in sayilar:
    print(i)

for i in sayilar:
    if i % 3 == 0:
        print(i)

for x in sayilar:
    toplam = x + toplam
print(toplam)

urunler = ["samsung s24", "samsung s22", "iphone 15", "iphone 14"]

sayaç = 0

for a in urunler:
    if "iphone" in a:
        print(a)

for a in urunler: 
    index = a.find("iphone")
    if index > -1:
        print(a)

for a in urunler:
    if a.startswith("iphone"):
        print(a)

for x in urunler:
    if "samsung" in x:
        sayaç = sayaç + 1
        print(x)
        print(sayaç)