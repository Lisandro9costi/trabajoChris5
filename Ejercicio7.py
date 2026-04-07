import os
os.system("cls")

pr = float(input("Ingrese un precio: "))
desc = float(input("Ingrese un descuento: "))

fin = pr - (pr * desc)/100

print(fin)