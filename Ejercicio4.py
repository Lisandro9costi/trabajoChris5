import os
os.system("cls")

contra = input("Ingresa tu contraseña: ")

def validar(csa):
    larg = len(csa) >= 8
    mayus = False
    mins = False
    nums = False
    digt = False
    
    for c in csa:
        if c.isupper():
            mayus = True
        
        if c.islower():
            mins = True
        
        if c.isdigit():
            nums = True
        
        if not c.isalnum():
            digt = True
    
    if (larg and mayus and mins and nums and digt):
        return True

if validar(contra):
    print("sirve")
else:
    print("no sirve")