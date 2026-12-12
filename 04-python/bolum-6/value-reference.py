# #value tipleri 
# x = 10
# y = 20
# x = y
# y = 30
# print(x,y)

a = ["elma", "armut"]
b = ["elma", "armut"]

a = b
a[0] = "üzüm"
print(a,b)

# liste kopyalama
listeA = [10,20]
# listeB = listeA.copy() # 1.Yöntem
# listeB = list(listeA) # 2.Yöntem

listeB[0] = 30

print(listeA, listeB)