try: 
    a = int(input("Bir sayi giriniz: "))
    b = int(input("Bir sayi giriniz: "))
    sonuc = (a + b)
    print(f"Girilen sayilarin toplami: {sonuc}")

except:
    print("Lütfen harf veya özel karakter girmeyiniz sadece sayi giriniz.")