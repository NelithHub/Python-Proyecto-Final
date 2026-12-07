import os
import sqlite3
from colorama import Fore, Style, init

init(autoreset=True)

def conectar_bd():
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    return conexion, cursor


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

def insertar_producto(nombre, descripcion, cantidad, precio, categoria):
    conexion, cursor = conectar_bd()
    cursor.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))
    conexion.commit()
    conexion.close()


def obtener_productos():
    conexion, cursor = conectar_bd()
    cursor.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM productos
    """)
    productos = cursor.fetchall()
    conexion.close()
    return productos

def obtener_producto_por_id(id_producto):
    """Busca un producto por su ID exacto. Devuelve la tupla o None si no existe."""
    conexion, cursor = conectar_bd()
    cursor.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM productos
        WHERE id = ?
    """, (id_producto,))
    producto = cursor.fetchone()
    conexion.close()
    return producto


def buscar_productos(campo, termino):
    """Busca productos por 'id', 'nombre' o 'categoria' y devuelve una lista."""
    conexion, cursor = conectar_bd()

    if campo == "id":
        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE id = ?
        """, (termino,))
    elif campo == "nombre":
        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE LOWER(nombre) LIKE LOWER(?)
            ORDER BY id ASC
        """, (f"%{termino}%",))
    elif campo == "categoria":
        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE LOWER(categoria) LIKE LOWER(?)
            ORDER BY id ASC
        """, (f"%{termino}%",))
    else:
        conexion.close()
        return []

    resultados = cursor.fetchall()
    conexion.close()
    return resultados


def pedir_texto_obligatorio(mensaje):
    valor = input(mensaje).strip()
    while valor == "":
        print(Fore.RED + "El campo no puede quedar vacío.")
        valor = input(mensaje).strip()
    return valor



def pedir_entero_positivo(mensaje):
    valor = input(mensaje).strip()
    while not valor.isdigit() or int(valor) == 0:
        print(Fore.RED + "El valor debe ser un número entero mayor a 0.")
        valor = input(mensaje).strip()
    return int(valor)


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

def eliminar_producto(id_producto):
    """Elimina un producto de la tabla 'productos' según su ID."""
    conexion, cursor = conectar_bd()
    cursor.execute("""
        DELETE FROM productos
        WHERE id = ?
    """, (id_producto,))
    conexion.commit()
    conexion.close()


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
        print("1. Buscar por ID")
        print("2. Buscar por nombre")
        print("3. Buscar por categoría")
        sub_opcion = input("Elige un criterio (1-3): ").strip()

        if sub_opcion == "1":
            id_buscado = pedir_entero_positivo("Ingresa el ID del producto: ")
            encontrados = buscar_productos("id", id_buscado)
        elif sub_opcion == "2":
            nombre_buscado = pedir_texto_obligatorio("Ingresa el nombre a buscar: ")
            encontrados = buscar_productos("nombre", nombre_buscado)
        elif sub_opcion == "3":
            cat_buscada = pedir_texto_obligatorio("Ingresa la categoría a buscar: ")
            encontrados = buscar_productos("categoria", cat_buscada)
        else:
            print(Fore.RED + "Criterio no válido.")
            continue

        if len(encontrados) == 0:
            print(Fore.YELLOW + "No se encontraron productos con ese criterio.")
        else:
            for producto in encontrados:
                id_prod, nombre, descripcion, cantidad, precio, categoria = producto
                desc_texto = descripcion if descripcion else "Sin descripción"
                cat_texto = categoria if categoria else "Sin categoría"
                print(
                    f"ID: {id_prod} | Producto: {nombre} | Categoría: {cat_texto} | "
                    f"Cantidad: {cantidad} | Precio: ${precio} | Descripción: {desc_texto}"
                )

    elif opcion == "4":
        print(Fore.CYAN + "\n--- Eliminar producto ---")
        id_eliminar = pedir_entero_positivo("Ingresa el ID del producto a eliminar: ")
        producto = obtener_producto_por_id(id_eliminar)

        if producto is None:
            print(Fore.RED + f"No existe ningún producto con el ID {id_eliminar}.")
        else:
            id_prod, nombre, descripcion, cantidad, precio, categoria = producto
            print(
                f"Producto encontrado: {Fore.YELLOW}{nombre}{Style.RESET_ALL} "
                f"(Categoría: {categoria or 'Sin categoría'} | Stock: {cantidad} | Precio: ${precio})"
            )
            confirmacion = input("¿Estás segura de eliminar este producto? (s/n): ").strip().lower()

            if confirmacion == "s":
                eliminar_producto(id_eliminar)
                print(Fore.GREEN + f"Producto con ID {id_eliminar} eliminado correctamente.")
            else:
                print(Fore.YELLOW + "Eliminación cancelada.")

    elif opcion == "5":
        print(Fore.GREEN + "\n¡Gracias por usar el inventario de la artística! Hasta luego.")

    else:
        print(Fore.RED + "\n Opción no válida. Elige un número del 1 al 5.")