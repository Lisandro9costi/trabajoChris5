import os
os.system("cls")

cel = float(input("Introduce la temperatura en grados Celsius: "))

far = (cel * 9/5) + 32
print(f"La temperatura en grados Fahrenheit es: {far:.2f}")