while True:
    try:
        x = int(input("Bir sayi giriniz: "))
        y = int(input("Bir sayi giriniz: "))
        sonuc = (x /y)

    except (ZeroDivisionError, ValueError)as e:
        print("Hata olustu: ", e)

    except Exception as e:
        print("Bilinmeyen bir hata olustu: ", e)

    else :
        break

    finally:
        print("Program sonlandi.")