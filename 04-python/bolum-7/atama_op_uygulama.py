a, b, c = 4, 8, (12,2)

# sayi1 = float(input("Lütfen bir sayı giriniz:    "))
# sayi2 = float(input("Lütfen bir sayı daha giriniz:    "))
# c_son = c[0] + c[1]
# c_son = sum(c) #sum tuple içindeki sayıları toplamaya yarar
# print(c_son) 

# toplam = a + b + c_son
# sonuc = toplam - (sayi * 2)
# print(sonuc)

# bolme = c_son // b
# print(bolme)

# print(toplam % 7)

# us = b ** a
# print(us)

# a, *b, c = (2, 4, 6, 8, 13)

# print(*b)
# print(c ** 3)

a, b, *c = (2,4,6,8,13) 
top = sum(c) # *c yazarsak paketi açıp tek tek almak oldupu için kabul etmez ama düz c yazarsak o zaman toplar
print(top)

