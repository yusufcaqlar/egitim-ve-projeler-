# for => List
sayilar = [1,2,3,4,5,6,7,8,9]

# while => koşullu

i = 0
while i <= 10 :
    i += 1
    print("Merhaba canim")


i = 0

while(i < len(sayilar)):
    print(sayilar[i])
    i += 1

username = ""

while not username: 
    username = input("kullanici adi: ")

print("girilen username: {}".format(username))


