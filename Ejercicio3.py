import os
os.system("cls")

n = int(input("Introduce un número entero: "))

a = 0
b = 1

print("Secuencia de Fibonacci:")

for i in range(n):
    print(a)
    a = b
    b = a+b