import os
import pickle

TXT_FILE = "peliculas.txt"
BIN_FILE = "stats_pelis.bin"

def crear_archivo_texto():
    if not os.path.exists(TXT_FILE):
        with open(TXT_FILE, "w") as f:
            f.write("=== COLECCIÓN DE PELÍCULAS ===\n")
        print("Archivo de texto creado correctamente.\n")

def agregar_pelicula():
    try:
        print("\n--- Agregar nueva película ---")
        titulo = input("Título de la película: ").strip()
        if titulo == "":
            raise ValueError("El título no puede estar vacío.")

        genero = input("Género: ").strip()
        director = input("Director: ").strip()
        anio = input("Año de estreno: ").strip()

        if not anio.isdigit():
            raise ValueError("El año debe ser un número.")

        with open(TXT_FILE, "a") as f:
            f.write(f"{titulo} | Género: {genero} | Director: {director} | Año: {anio}\n")

        print("\n--- Estadísticas (0–100) ---")
        try:
            popularidad = int(input("Popularidad: "))
            if not 0 <= popularidad <= 100:
                raise ValueError("La popularidad debe estar entre 0 y 100.")

            calificacion = int(input("Calificación del público: "))
            if not 0 <= calificacion <= 100:
                raise ValueError("La calificación debe estar entre 0 y 100.")

        except ValueError as e:
            print(f"Error en estadísticas: {e}")
            return

        guardar_datos_binarios(titulo, {
            "popularidad": popularidad,
            "calificacion": calificacion
        })

        print("\nPelícula agregada correctamente.\n")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

def mostrar_coleccion():
    try:
        print("\n=== COLECCIÓN COMPLETA ===")
        with open(TXT_FILE, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("El archivo no existe. Agrega una película para crearlo.\n")

def buscar_pelicula():
    try:
        print("\n--- Buscar película ---")
        titulo = input("Título: ").strip()
        if titulo == "":
            raise ValueError("La búsqueda no puede estar vacía.")

        with open(TXT_FILE, "r") as f:
            encontrado = False
            for linea in f:
                if linea.lower().startswith(titulo.lower()):
                    print("\nEncontrado:")
                    print(linea)
                    encontrado = True
                    break

            if not encontrado:
                print("No se encontró esa película.\n")

    except FileNotFoundError:
        print("Primero debes agregar una película.\n")
    except ValueError as e:
        print(f"Error: {e}")

def guardar_datos_binarios(titulo, datos):
    try:
        lista = {}
        if os.path.exists(BIN_FILE):
            with open(BIN_FILE, "rb") as f:
                lista = pickle.load(f)

        lista[titulo] = datos

        with open(BIN_FILE, "wb") as f:
            pickle.dump(lista, f)

    except Exception as e:
        print(f"Error al guardar datos binarios: {e}")

def mostrar_datos_binarios():
    try:
        print("\n=== ESTADÍSTICAS DE PELÍCULAS ===")
        with open(BIN_FILE, "rb") as f:
            datos = pickle.load(f)

        for titulo, stats in datos.items():
            print(f"{titulo}: Popularidad={stats['popularidad']} | Calificación={stats['calificacion']}")

    except FileNotFoundError:
        print("Todavía no existen estadísticas guardadas.\n")
    except Exception as e:
        print(f"Error al leer archivo binario: {e}")

def menu():
    crear_archivo_texto()

    while True:
        print("\n===============================================")
        print("         🎬 MI COLECCIÓN DE PELÍCULAS  🎬")
        print("===============================================\n")

        print("1. Agregar película")
        print("2. Mostrar colección completa")
        print("3. Buscar película por título")
        print("4. Mostrar estadísticas (binario)")
        print("5. Salir")

        opcion = input("\nSelecciona una opción: ")

        try:
            if opcion == "1":
                agregar_pelicula()
            elif opcion == "2":
                mostrar_coleccion()
            elif opcion == "3":
                buscar_pelicula()
            elif opcion == "4":
                mostrar_datos_binarios()
            elif opcion == "5":
                print("Saliendo...")
                break
            else:
                raise ValueError("Opción inválida. Intenta nuevamente.")
        except ValueError as e:
            print(f"Error: {e}")
        finally:
            print("--------------------------------------------------")

menu()

