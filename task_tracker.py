import json
import os
import datetime

# --- CONFIGURACIÓN ---
ARCHIVO_JSON = "tareas.json"

# --- FUNCIONES DE BACKEND---
def cargar_tareas():
    """Lee el archivo JSON y devuelve una lista de diccionarios."""
    if not os.path.exists(ARCHIVO_JSON):
        return [] 
    try:
        with open(ARCHIVO_JSON, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, ValueError):
        return [] 
    
def guardar_tareas(lista_tareas):
    """Guarda la lista de diccionarios en el archivo JSON."""
    with open(ARCHIVO_JSON, "w") as f:
        # indent=4 hace que el archivo de texto se vea bonito y ordenado
        json.dump(lista_tareas, f, indent=4)

def obtener_fecha():
    return str(datetime.datetime.now())

# --- FUNCIONES PRINCIPALES ---
def agregar_tarea(lista_tareas):
    #datos tarea
    nombre = input("Ingrese el nombre de la tarea: ")   
    descripcion = input("Ingrese la descripción de la tarea: ")
    estado_input = input("Estado (H: Hecha / P: Progreso / NH: No hecha: ").lower()
    
    #estado
    if estado_input == 'h': estado = "hecha"
    elif estado_input == 'p': estado = "progreso"
    else: estado = "pendiente"
    
    #id único
    nuevo_id = 1 if len(lista_tareas) == 0 else lista_tareas[-1]["id"] + 1
    
    #diccionario
    nueva_tarea = {
        "id": nuevo_id,
        "descripcion": descripcion,
        "estado": estado,
        "createdAt": obtener_fecha(),
        "updatedAt": obtener_fecha()
    }

    lista_tareas.append(nueva_tarea)
    print(f"Tarea agregada con ID {nuevo_id}.")

def eliminar_tarea(lista_tareas):
    try:
        id_borrar = int(input("Ingrese el ID de la tarea a eliminar: "))
        lista_nueva = [t for t in lista_tareas if t["id"] != id_borrar]

        if len(lista_nueva) < len(lista_tareas):
            lista_tareas[:] = lista_nueva
            guardar_tareas(lista_tareas)
            print("Tarea eliminada.")
        else:
            print("ID no encontrado.")
    except ValueError:
        print("El ID debe ser un número entero.")

def actualizar_tarea(lista_tareas):
    try:
        id_actualizar = int(input("Ingrese el ID de la tarea a actualizar: "))
        encontrado = False

        for tarea in lista_tareas:
            if tarea["id"] == id_actualizar:
                print(f"Editando: {tarea['descripcion']}")
                nuevo_estado = input("Nuevo estado (H/NH/P): ").lower()
                
                if nuevo_estado == 'h':
                    nuevo_estado = "hecha"
                elif nuevo_estado == 'p':
                    nuevo_estado = "progreso"
                elif nuevo_estado == 'nh':
                    nuevo_estado = "no hecha"
                
                tarea["updatedAt"] = obtener_fecha()
                encontrado = True
                guardar_tareas(lista_tareas)    
                print("Tarea actualizada.") 
                break

        if not encontrado:
            print(f"No se encontró tarea con ID {id_actualizar}.")

    except ValueError:
        print("El ID debe ser un número entero.")

def listar_tareas(lista_tareas):
    print("\n--- TAREAS ---")

    if not lista_tareas:
        print("No hay tareas registradas.")
        return  
    
    for t in lista_tareas:
        print(f"[ID: {t['id']}] {t['descripcion']}")
        print(f"    Estado: {t['estado'].upper()}")

        print(f"Creada:      {t['createdAt']}")
        print(f"Actualizada: {t['updatedAt']}")
        print("-" * 40)
    
# --- BUCLE PRINCIPAL (MAIN LOOP) ---

def main():
    mis_tareas = cargar_tareas()

    while True:
        print("\n--- GESTOR DE TAREAS (JSON EDITION) ---")
        try:
            accion = int(input("\n1) Gestionar Tareas (Agregar/Eliminar/Actualizar)\n2) Ver Lista\n3) Salir: "))
        except ValueError:
            print("Por favor ingrese un número.")
            continue

        if accion == 1:
            try:
                sub_accion = int(input("\n¿Qué deseas hacer?\n1) Agregar\n2) Eliminar\n3) Actualizar: "))

                if sub_accion == 1:
                    agregar_tarea(mis_tareas)

                elif sub_accion == 2:
                    eliminar_tarea(mis_tareas)

                elif sub_accion == 3:
                    actualizar_tarea(mis_tareas)

                else:
                    print("Opción no válida.")

            except ValueError:
                print("Por favor ingrese un número válido.")
                continue        

        elif accion == 2:
            listar_tareas(mis_tareas)

        elif accion == 3:
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")

# Inicialización
if __name__ == "__main__":
    main()
