import os
import sqlite3
from colorama import Fore, Style, init

# Inicializa colorama para que los colores se vean bien en la terminal de Windows
init(autoreset=True)

# Guarda inventario.db en la misma carpeta donde está este archivo .py
RUTA_CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_BD = os.path.join(RUTA_CARPETA, "inventario.db")


# Conecta con inventario.db (si no existe, SQLite lo crea) y devuelve conexion y cursor
def conectar_bd():
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    return conexion, cursor


# Crea la tabla 'productos' con todas las columnas pedidas si todavía no existe
def inicializar_bd():
    conexion, cursor = conectar_bd()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)
    conexion.commit()
    conexion.close()


# Inserta un producto nuevo en la tabla 'productos'
def insertar_producto(nombre, descripcion, cantidad, precio, categoria):
    conexion, cursor = conectar_bd()
    cursor.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))
    conexion.commit()
    conexion.close()


# Obtiene todos los productos guardados en la tabla 'productos'
def obtener_productos():
    conexion, cursor = conectar_bd()
    cursor.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM productos
    """)
    productos = cursor.fetchall()
    conexion.close()
    return productos


# Pide un texto y repite mientras quede vacío o tenga solo espacios
def pedir_texto_obligatorio(mensaje):
    valor = input(mensaje).strip()
    while valor == "":
        print(Fore.RED + "El campo no puede quedar vacío.")
        valor = input(mensaje).strip()
    return valor


# Pide un número entero mayor a 0
def pedir_entero_positivo(mensaje):
    valor = input(mensaje).strip()
    while not valor.isdigit() or int(valor) == 0:
        print(Fore.RED + "El valor debe ser un número entero mayor a 0.")
        valor = input(mensaje).strip()
    return int(valor)


# Pide un precio mayor a 0 (acepta decimales como 1500.5)
def pedir_precio_positivo(mensaje):
    precio = input(mensaje).strip().replace(",", ".")
    while True:
        try:
            numero = float(precio)
            if numero > 0:
                return numero
        except ValueError:
            pass
        print(Fore.RED + "Ingresa un precio numérico mayor a 0.")
        precio = input(mensaje).strip().replace(",", ".")


# --- Programa principal ---
inicializar_bd()
opcion = ""

while opcion != "5":
    print(Fore.CYAN + Style.BRIGHT + "\n==================================")
    print(Fore.CYAN + Style.BRIGHT + " ARTISTICA - INVENTARIO")
    print(Fore.CYAN + Style.BRIGHT + "==================================")
    print(Fore.YELLOW + "1. " + Style.RESET_ALL + "Agregar productos")
    print(Fore.YELLOW + "2. " + Style.RESET_ALL + "Mostrar productos")
    print(Fore.YELLOW + "3. " + Style.RESET_ALL + "Buscar producto")
    print(Fore.YELLOW + "4. " + Style.RESET_ALL + "Eliminar producto")
    print(Fore.YELLOW + "5. " + Style.RESET_ALL + "Salir")
    opcion = input("Elige una opcion (1-5): ").strip()

    if opcion == "1":
        print(Fore.CYAN + "\n--- Agregar producto ---")
        nombre = pedir_texto_obligatorio("Ingresa el nombre del producto: ")
        categoria = pedir_texto_obligatorio("Ingresa la categoría del producto: ")
        descripcion = input("Ingresa una breve descripción: ").strip()
        cantidad = pedir_entero_positivo("Ingresa la cantidad disponible: ")
        precio = pedir_precio_positivo("Ingresa el precio del producto: ")

        insertar_producto(nombre, descripcion, cantidad, precio, categoria)
        print(Fore.GREEN + f"Producto '{nombre}' guardado correctamente en inventario.db.")

    elif opcion == "2":
        print(Fore.CYAN + "\n--- CATÁLOGO DE LA ARTÍSTICA ---")
        productos = obtener_productos()

        if len(productos) == 0:
            print(Fore.YELLOW + "Todavía no hay productos registrados en el inventario.")
        else:
            for producto in productos:
                id_prod, nombre, descripcion, cantidad, precio, categoria = producto
                desc_texto = descripcion if descripcion else "Sin descripción"
                cat_texto = categoria if categoria else "Sin categoría"
                print(
                    f"ID: {id_prod} | Producto: {nombre} | Categoría: {cat_texto} | "
                    f"Cantidad: {cantidad} | Precio: ${precio} | Descripción: {desc_texto}"
                )

    elif opcion == "3":
        print(Fore.CYAN + "\n--- Buscar producto ---")
        print(Fore.YELLOW + "Todavía pendiente de pasar a SQLite.")

    elif opcion == "4":
        print(Fore.CYAN + "\n--- Eliminar producto ---")
        print(Fore.YELLOW + "Todavía pendiente de pasar a SQLite.")

    elif opcion == "5":
        print(Fore.GREEN + "\n¡Gracias por usar el inventario de la artística! Hasta luego.")

    else:
        print(Fore.RED + "\nOpción no válida. Elige un número del 1 al 5.")