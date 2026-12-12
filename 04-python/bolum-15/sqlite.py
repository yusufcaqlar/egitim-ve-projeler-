import sqlite3

connection = sqlite3.connect("chinook.db")


cursor = connection.cursor()

cursor.execute("SELECT * FROM customers")
resullt = cursor.fetchall()

for customer in resullt:
    print(customer[1] + " " + customer[2])


connection.close()
print("Veritabani oluşturuldu.")
