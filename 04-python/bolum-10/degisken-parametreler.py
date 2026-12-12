sayilar = (10,20,30,40,50)

def toplam(liste):
    sonuc = 0
    for i in liste:
        sonuc += i 
    return sonuc

sonuc = toplam(sayilar)
print(sonuc)

def toplam(*args):
    print(args)
    print(type(args))
    sonuc = 0
    for i in args:
        sonuc += i
    return sonuc

sonuc = toplam(10,20,30,40,50)

print(sonuc)