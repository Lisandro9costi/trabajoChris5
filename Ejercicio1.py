import os
os.system("cls")

peso = float(input("Introduce tu peso en kg: "))
altura = float(input("Introduce tu altura en metros: "))

IMC = peso / (altura ** 2)
talle = ""

if IMC < 18.5:
    talle = "Bajo peso"
elif 18.5 <= IMC < 25:
    talle = "Peso normal"
elif 25 <= IMC < 30:
    talle = "Sobrepeso"
elif 30 <= IMC < 35:
    talle = "Obesidad grado 1"

print(f"Tu IMC es: {IMC:.2f} y tu talle es: {talle}")