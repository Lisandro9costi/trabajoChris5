import os
os.system("cls")
import random
import string

largo = int(input("Ingresa el largo de la contraseña: "))

let = string.ascii_letters
num = string.digits
sim = string.punctuation

caracteres = let + num + sim

con = ""

for i in range(largo):
    con += random.choice(caracteres)

print("La contraseña generada es:", con)