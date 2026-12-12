yas = int(input("Lütfen yasınızı giriniz:   "))
veli_izni = str(input("Veli izni var mı, varsa True yoksa False giriniz:   "))

if (yas >= 18) or (veli_izni == ("True")):
    print("İşte Çalışabilirsiniz.")

else: 
    print("Maalesef ne yasınız ne de veli izniniz uyuşmuyor.")

notum = float(input("Notunuzu Giriniz:  "))
sonuc = (notum > 50) and (notum <= 100)
print(f"{notum} puanla  sınıfı geçme durumunuz: {sonuc}")

not_ort = int(input("Not ortlamanızı giriniz: "))
Zayif_not = bool(input("Eğer zayıf notunuz varsa Giriniz Yoksa Boş bırakınız:"))
print(not_ort)
print(Zayif_not)
sonuc =  (not_ort >= 70) and (not_ort < 85) and (Zayif_not == False)
print(f"{not_ort} ortalama ve zayıf not durumunuz {Zayif_not} olduğundan teşekkür alma durumunuz: {sonuc}")

mez_durumu = str(input("Neyden Mezunsunuz (Lise, Önlisans, Lisans: )"))
sigara = bool(input("Sigara içiyor musunuz(İçmiyorsanız bu kısmı geçebilirsiniz)"))

mez = (mez_durumu ==  "Önlisans") or (mez_durumu == "Lisans")
print(mez) 
sonuc = (mez == True) and (sigara == False)
print(f"{mez_durumu} mezunu durumunuz bizim için {mez} ve sigara içme durumunuz {sigara} olduğundan dolayı işe alım durumunuz {sonuc}dur")

email = "yusuf@gmail.com"
kullanici = "yusufi"
ilk = input("email ya da kullanıcı adınızı giriniz: ")
ilkim = (ilk == email) or (ilk == kullanici)
# print(sonuc)
iki = "123456"
parola = input("Parolanizi giriniz: ")
ikincim = (parola == iki)
# print(ikincim)
sonuc = (ilkim == True) and (ikincim == True)
print(f"Girdiğiniz bilgilerle giriş durumunuz: {sonuc}")


