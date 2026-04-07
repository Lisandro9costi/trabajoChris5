import os
import random
os.system("cls")

rand = random.randint(1, 100)

while True:
    num = int(input("Di un número "))
    
    if num > rand:
        os.system("cls")
        print("Abajo")
    elif num < rand:
        os.system("cls")
        print("Arriba")
    elif num == rand:
        os.system("cls")
        print("Le pegaste")
        break