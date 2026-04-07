import os

tareas = []

def agregar_tarea():
    descripcion = input("Descripción de la tarea: ")
    fecha = input("Fecha de vencimiento: ")
    
    tarea = {
        "descripcion": descripcion,
        "fecha": fecha,
        "completada": False
    }
    
    tareas.append(tarea)
    print("✅ Tarea agregada")

def mostrar_tareas():
    if not tareas:
        print("No hay tareas")
        return
    
    print("\n📋 Lista de tareas:")
    for i, t in enumerate(tareas):
        estado = "✔" if t["completada"] else "✘"
        print(f"{i}. {t['descripcion']} - {t['fecha']} [{estado}]")

def completar_tarea():
    mostrar_tareas()
    try:
        i = int(input("Número de tarea a completar: "))
        tareas[i]["completada"] = True
        print("✅ Tarea completada")
    except:
        print("❌ Error")

def eliminar_tarea():
    mostrar_tareas()
    try:
        i = int(input("Número de tarea a eliminar: "))
        tareas.pop(i)
        print("🗑 Tarea eliminada")
    except:
        print("❌ Error")

# Programa principal
while True:
    os.system("cls")  # en Linux/Mac usar "clear"
    
    print("\n--- ADMINISTRADOR DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        agregar_tarea()
    elif opcion == "2":
        mostrar_tareas()
    elif opcion == "3":
        completar_tarea()
    elif opcion == "4":
        eliminar_tarea()
    elif opcion == "5":
        print("👋 Saliendo...")
        break
    else:
        print("❌ Opción inválida")
    
    input("\nPresiona Enter para continuar...")