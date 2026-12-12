# f = open("deneme")


# print(f.readline())

with open("deneme", encoding="utf-8") as file:
    for i in file:
        print(i, end="")
        