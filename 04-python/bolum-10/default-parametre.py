def selamlama(isim, selam = "Selamlaar"):
    return f"{selam}, {isim}"

yaz = selamlama("Yusuf", "Günaydin") # Günaydin, Yusuf
yaz = selamlama("Yusuf") #Selamlaar, Yusuf
print(yaz)

def usAlma(taban,us=2):
    return (taban ** us)

print(usAlma(2,3))
print(usAlma(9))

def toplam(a,b):
    return (a+b)

def cikarma(a,b):
    return (a-b)

def islem(a,b,fn = toplam):
    return fn(a,b)

sonuc = islem(10,20,cikarma)
sonuc = islem(10,20)
sonuc = islem(10,20,toplam)

print(sonuc)