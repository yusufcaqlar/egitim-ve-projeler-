# with open("markalar.txt", "a") as file:
#     file.write("6-BMW")

with open("markalar.txt", "r+") as file: 
    file.seek(0)
    file.write("1-FIAT")


with open("markalar.txt", "r") as file:
    print(file.read())
