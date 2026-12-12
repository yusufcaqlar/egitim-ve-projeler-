class BankaHesabi:
    def __init__(self, hesapSahibi):
        self.hesapSahibi = hesapSahibi
        self.bakiye = 0

    def paraYatir(self, miktar):
        self.bakiye += miktar
        return self.bakiye

    def paraCek(self, miktar2):
        if self.bakiye >= miktar2:
            self.bakiye -= miktar2
            return self.bakiye
        else:
            return "Yetersiz bakiye."

    def getMoney(self):
        return self.bakiye

BankaHesabim = BankaHesabi("Yusuf")

# a = int(input("Yapmak istediginiz islemi seciniz: 1-Para Yatirma 2-Para Cekme: "))
# miktar = int(input("Miktari giriniz: "))

# if a == 1:
#     print(BankaHesabim.paraYatir(miktar))

# elif a == 2:
#     if BankaHesabim.bakiye >= miktar:
#         print(BankaHesabim.paraCek(miktar))
#     elif BankaHesabim.bakiye < miktar:
#         print("Yetersiz bakiye.")

sonuc = BankaHesabim.paraYatir(1000)
print(sonuc)
sonuc1 = BankaHesabim.getMoney()
print(sonuc1)
sonuc2 = BankaHesabim.paraCek(500)
print(sonuc2)
sonuc3 = BankaHesabim.getMoney()
print(sonuc3)


