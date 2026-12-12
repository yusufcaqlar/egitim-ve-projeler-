# # bilgiler = {"KullaniciIsmi" : "x",
# #              "KullaniciSifre" : "",
# #              "HesapTürü" : ""}

# # KullaniciIsimG = input("Lütfen Kullanici İsminizi Giriniz: ")
# # KullaniciSifreG = int(input("Şifrenizi Giriniz: "))
# # KullaniciHesap = input("Hesap Türünüzü Giriniz:")
# # bilgiler.update({"KullaniciIsmi" : KullaniciIsimG})
# # bilgiler.update({"KullaniciSifre" : KullaniciSifreG})
# # bilgiler.update({"KullaniciHesap" : KullaniciHesap})
# # print(bilgiler)
# GBilgiler = [{"isim" : "yusuf",
#               "sifre" : "12345",
#               "bakiye" : "10000",
#               "ekHesap" : "5000"},
#               {"isim" : "enege",
#                "sifre" : "811234", 
#                "bakiye" : "7000", 
#                "ekHesap" : "1000"}
#             ]


# def giris():
#     iIsim = input("Hesap İsminizi Giriniz:  ")
#     sSifre = input("Hesap sifrenizi giriniz")

#     Girdimi = False

#     for hesap in GBilgiler : 
#         if hesap["isim"] == iIsim and hesap["sifre"] == sSifre:
#             Girdimi = True
#             menu()

#     if not (Girdimi): 
#         print("Yanliş Bilgi Girildi")



# def paraCekme():
#     print("Para Çekmek Ekranina Hoşgeldiniz:    ")
#     cekme = int(input("Lütfen Çekmek İstediğiniz Miktari Giriniz:   "))
#     while ((cekme < 1) or (cekme >= 20000)):
#         print("Yanliş Miktar Girdiniz Lütfen Tekrardan Giriniz: ")
#         break

# def paraYatirma(HesapBakiye):
#     yatirma = int(input("Yatirmak İstediğiniz Miktari Giriniz:  "))
#     HesapBakiye += yatirma
#     print(HesapBakiye)

# def BakiyeSorgulama():
#     print(HesapBakiye)

# def menu():

#     secim = int(input("Menüye HoşGeldiniz Yapmak İstediğiniz İşlemi Seçiniz:" \
#     "-----------------------------------------------------------------------------------------------------------" \
#     " 1-ParaÇekme 2-ParaYatirma 3-BakiyeSorgulama "))

#     if (secim == 1):
#         paraCekme()

#     elif (secim == 2):
#         paraYatirma(GBilgiler["bakiye"])

#     elif (secim == 3):
#         BakiyeSorgulama()

#     menu()   

# giris()


hesaplar = [
    {"ad" : "yusuf",
     "sifre" : "12345",
     "bakiye" : 20000,
     "ekHesap" : 5000,
     },

    {"ad" : "enege",
     "sifre" : "54321",
     "bakiye" : 7000,
     "ekHesap" : 3000,
     }
]

def menu(hesap):
    print("\n")

    print(f"Merhaba {hesap['ad']} ne işlem yapmak istersiniz ")

    print("Menüye HoşGeldiniz Yapmak İstediğiniz İşlemi Seçiniz:" \
    "-----------------------------------------------------------------------------------------------------------" \
     " 1-ParaÇekme 2-ParaYatirma 3-BakiyeSorgulama ")

    secim = input("Yapmak istediğiniz işlemi seçiniz: ")

    if secim == "1":
        paracekme(hesap)

    elif secim == "2":
        parayatirma(hesap)

    elif secim == "3":
        bakiyesorgulama(hesap)

    else:
        print("yanlış tuşlama yaptınız")
        menu(hesap)

def parayatirma(hesap):
    pass

def paracekme(hesap):
    miktar = float(input("Çekmek istediğiniz miktari giriniz: "))
    if hesap['bakiye'] >= miktar: 
        hesap['bakiye'] -= miktar
        print(f"Al parani eve erken git Kalan Bakiye: {hesap['bakiye']}")

    else: 
        toplam = hesap["bakiye"] + hesap["ekHesap"]

        if toplam >= miktar:
            izin = input("Ek Hesabi Kullanmak Ister misiniz: (e/h)")

            if izin == "e": 
                KMiktar = miktar - hesap["bakiye"]
                hesap["bakiye"] = 0
                hesap["ekHesap"] -= KMiktar
                print("Paranizi Alabilirsiniz")

            else:
                print("paran yetmedi ZUHAHAHAHHAHA")
                menu(hesap)

        

def bakiyesorgulama(hesap): 
    print(f'{hesap["ad"]} adli hesabinizda ana bakiye: {hesap["bakiye"]} \n ek hesabinizda ise {hesap["ekHesap"]} tldir')

def login():
    username = input("Hesap ismini giriniz: ")
    password = input("Hesap şifrenizi giriniz: ")

    Girdimi = False

    for hesap in hesaplar:
        if hesap["ad"] == username and hesap["sifre"] == password:
            Girdimi = True
            menu(hesap)
            break

    else:
        print("Yanlış hesap girdiniz!!!")

login()