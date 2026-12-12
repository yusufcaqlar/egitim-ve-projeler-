c = float(input("Dairenin yarıçapını giriniz: "))
pi = 3
alan = pi * c * c
print("Dairenin alanı: " + str(alan))
cevre = 2 * pi * c
print("Dairenin çevresi: " + str(cevre))


k = float(input("Mil'e çevirmek istediğiniz kilometreyi giriniz: "))
mil = k / 1.609344
print(str(k) + " kilometre " + str(mil) + " dönüştürülen mil değeridir.")