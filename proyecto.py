import sqlite3
from colorama import init, Fore, Style


# ---------------------------------------------------------------------
# BASE DE DATOS
# ---------------------------------------------------------------------
DB_NOMBRE = "inventario.db"


def conectar():
    """Abre y devuelve una conexión a la base de datos SQLite."""
    return sqlite3.connect(DB_NOMBRE)


def crear_tabla():
    """Crea la tabla 'productos' con los campos requeridos si no existe."""
    conexion = conectar()
    conexion.execute("""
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


def crear_producto(nombre, descripcion, cantidad, precio, categoria):
    """Inserta un nuevo producto en la tabla 'productos'."""
    conexion = conectar()
    conexion.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))
    conexion.commit()
    conexion.close()


def listar_productos():
    """Devuelve todos los productos registrados ordenados por ID."""
    conexion = conectar()
    filas = conexion.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM productos
        ORDER BY id ASC
    """).fetchall()
    conexion.close()
    return filas


def obtener_producto_por_id(id_producto):
    """Devuelve una fila por ID exacto o None si no existe."""
    conexion = conectar()
    fila = conexion.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM productos
        WHERE id = ?
    """, (id_producto,)).fetchone()
    conexion.close()
    return fila


def buscar_productos(campo, busqueda):
    """Busca productos por 'id', 'nombre' o 'categoria'."""
    conexion = conectar()
    if campo == "id":
        filas = conexion.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE id = ?
        """, (busqueda,)).fetchall()
    elif campo == "nombre":
        filas = conexion.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE LOWER(nombre) LIKE LOWER(?)
            ORDER BY id ASC
        """, (f"%{busqueda}%",)).fetchall()
    elif campo == "categoria":
        filas = conexion.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE LOWER(categoria) LIKE LOWER(?)
            ORDER BY id ASC
        """, (f"%{busqueda}%",)).fetchall()
    else:
        filas = []
    conexion.close()
    return filas


def actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria):
    """Actualiza los datos de un producto existente según su ID."""
    conexion = conectar()
    conexion.execute("""
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """, (nombre, descripcion, cantidad, precio, categoria, id_producto))
    conexion.commit()
    conexion.close()


def eliminar_producto(id_producto):
    """Elimina un producto por ID y devuelve su registro previo (o None)."""
    eliminado = obtener_producto_por_id(id_producto)
    conexion = conectar()
    conexion.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
    conexion.commit()
    conexion.close()
    return eliminado


def obtener_productos_stock_bajo(limite):
    """Devuelve los productos cuya cantidad es menor o igual al límite."""
    conexion = conectar()
    filas = conexion.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM productos
        WHERE cantidad <= ?
        ORDER BY cantidad ASC, id ASC
    """, (limite,)).fetchall()
    conexion.close()
    return filas


# ---------------------------------------------------------------------
# ENTRADA DE DATOS
# ---------------------------------------------------------------------
def pedir_texto_obligatorio(mensaje):
    """Pide un texto y repite mientras quede vacío."""
    valor = input(mensaje).strip()
    while valor == "":
        print(Fore.RED + "El campo no puede quedar vacío.")
        valor = input(mensaje).strip()
    return valor

def pedir_entero_positivo(mensaje):
    """Pide un número entero mayor a 0."""
    valor = input(mensaje).strip()
    while not valor.isdigit() or int(valor) == 0:
        print(Fore.RED + "El valor debe ser un número entero mayor a 0.")
        valor = input(mensaje).strip()
    return int(valor)


def pedir_entero_no_negativo(mensaje):
    """Pide un número entero igual o mayor a 0 (útil para límites o stock)."""
    valor = input(mensaje).strip()
    while not valor.isdigit():
        print(Fore.RED + "El valor debe ser un número entero igual o mayor a 0.")
        valor = input(mensaje).strip()
    return int(valor)


def pedir_precio_positivo(mensaje):
    """Pide un número decimal mayor a 0 (acepta coma o punto)."""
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


# ---------------------------------------------------------------------
# SALIDA DE DATOS
# ---------------------------------------------------------------------
def mostrar_menu():
    """Muestra el menú principal y devuelve la opción elegida."""
    print(Fore.CYAN + Style.BRIGHT + "\n==================================")
    print(Fore.CYAN + Style.BRIGHT + " ARTISTICA - INVENTARIO")
    print(Fore.CYAN + Style.BRIGHT + "==================================")
    print(Fore.YELLOW + "1. " + Style.RESET_ALL + "Agregar producto")
    print(Fore.YELLOW + "2. " + Style.RESET_ALL + "Mostrar productos")
    print(Fore.YELLOW + "3. " + Style.RESET_ALL + "Buscar producto")
    print(Fore.YELLOW + "4. " + Style.RESET_ALL + "Actualizar producto")
    print(Fore.YELLOW + "5. " + Style.RESET_ALL + "Eliminar producto")
    print(Fore.YELLOW + "6. " + Style.RESET_ALL + "Reporte de stock bajo")
    print(Fore.YELLOW + "7. " + Style.RESET_ALL + "Salir")
    return input(Fore.WHITE + "Elige una opcion (1 - 7): ").strip()


def mostrar_productos(productos):
    """Imprime una lista de productos y devuelve cuántos se mostraron."""
    for producto in productos:
        id_prod, nombre, descripcion, cantidad, precio, categoria = producto
        desc_texto = descripcion if descripcion else "Sin descripción"
        cat_texto = categoria if categoria else "Sin categoría"
        print(
            f"ID: {id_prod} | Producto: {nombre} | Categoría: {cat_texto} | "
            f"Cantidad: {cantidad} | Precio: ${precio:.2f} | Descripción: {desc_texto}"
        )
    return len(productos)


# ---------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------
init(autoreset=True)
crear_tabla()
opcion = ""

while opcion != "7":
    opcion = mostrar_menu()

    if opcion == "1":
        print(Fore.CYAN + "\n--- Agregar producto ---")
        nombre = pedir_texto_obligatorio("Ingresa el nombre del producto: ")
        categoria = pedir_texto_obligatorio("Ingresa la categoría del producto: ")
        descripcion = input("Ingresa una breve descripción (opcional): ").strip()
        cantidad = pedir_entero_positivo("Ingresa la cantidad disponible: ")
        precio = pedir_precio_positivo("Ingresa el precio del producto: ")

        crear_producto(nombre, descripcion, cantidad, precio, categoria)
        print(Fore.GREEN + f"Producto '{nombre}' guardado correctamente en {DB_NOMBRE}.")

    elif opcion == "2":
        print(Fore.CYAN + "\n--- Catálogo de la artística ---")
        total = mostrar_productos(listar_productos())
        if total == 0:
            print(Fore.YELLOW + "Todavía no hay productos registrados en el inventario.")

    elif opcion == "3":
        print(Fore.CYAN + "\n--- Buscar producto ---")
        if len(listar_productos()) == 0:
            print(Fore.YELLOW + "Todavía no hay productos registrados en el inventario.")
        else:
            print("1. Buscar por ID")
            print("2. Buscar por nombre")
            print("3. Buscar por categoría")
            criterio = input("Elige un criterio (1-3): ").strip()

            if criterio == "1":
                id_buscado = pedir_entero_positivo("Ingresa el ID del producto: ")
                encontrados = buscar_productos("id", id_buscado)
            elif criterio == "2":
                nombre_buscado = pedir_texto_obligatorio("Ingresa el nombre a buscar: ")
                encontrados = buscar_productos("nombre", nombre_buscado)
            elif criterio == "3":
                cat_buscada = pedir_texto_obligatorio("Ingresa la categoría a buscar: ")
                encontrados = buscar_productos("categoria", cat_buscada)
            else:
                print(Fore.RED + "Criterio no válido.")
                continue

            if mostrar_productos(encontrados) == 0:
                print(Fore.YELLOW + "No se encontraron productos con ese criterio.")

    elif opcion == "4":
        print(Fore.CYAN + "\n--- Actualizar producto por ID ---")
        lista = listar_productos()
        if len(lista) == 0:
            print(Fore.YELLOW + "Todavía no hay productos registrados en el inventario.")
        else:
            mostrar_productos(lista)
            id_actualizar = pedir_entero_positivo("Ingresa el ID del producto a actualizar: ")
            producto = obtener_producto_por_id(id_actualizar)

            if producto is None:
                print(Fore.RED + f"No existe ningún producto con el ID {id_actualizar}.")
            else:
                _, nombre_actual, desc_actual, cant_actual, precio_actual, cat_actual = producto
                print(Fore.YELLOW + "Dejá el campo vacío y apretá Enter para conservar el valor actual.")

                nuevo_nombre = input(f"Nombre [{nombre_actual}]: ").strip()
                nombre_final = nuevo_nombre if nuevo_nombre else nombre_actual

                nueva_cat = input(f"Categoría [{cat_actual or ''}]: ").strip()
                cat_final = nueva_cat if nueva_cat != "" else cat_actual

                nueva_desc = input(f"Descripción [{desc_actual or ''}]: ").strip()
                desc_final = nueva_desc if nueva_desc != "" else desc_actual

                while True:
                    entrada_cant = input(f"Cantidad [{cant_actual}]: ").strip()
                    if entrada_cant == "":
                        cant_final = cant_actual
                        break
                    if entrada_cant.isdigit() and int(entrada_cant) >= 0:
                        cant_final = int(entrada_cant)
                        break
                    print(Fore.RED + "El valor debe ser un número entero igual o mayor a 0.")

                while True:
                    entrada_precio = input(f"Precio [{precio_actual}]: ").strip().replace(",", ".")
                    if entrada_precio == "":
                        precio_final = precio_actual
                        break
                    try:
                        numero_precio = float(entrada_precio)
                        if numero_precio > 0:
                            precio_final = numero_precio
                            break
                    except ValueError:
                        pass
                    print(Fore.RED + "Ingresa un precio numérico mayor a 0.")

                actualizar_producto(
                    id_actualizar,
                    nombre_final,
                    desc_final,
                    cant_final,
                    precio_final,
                    cat_final,
                )
                print(Fore.GREEN + f"Producto con ID {id_actualizar} actualizado correctamente.")

    elif opcion == "5":
        print(Fore.CYAN + "\n--- Eliminar producto por ID ---")
        lista = listar_productos()
        if len(lista) == 0:
            print(Fore.YELLOW + "Todavía no hay productos registrados en el inventario.")
        else:
            mostrar_productos(lista)
            id_eliminar = pedir_entero_positivo("Ingresa el ID del producto a eliminar: ")
            producto = obtener_producto_por_id(id_eliminar)

            if producto is None:
                print(Fore.RED + f"No existe ningún producto con el ID {id_eliminar}.")
            else:
                print(
                    f"Producto seleccionado: {Fore.YELLOW}{producto[1]}{Style.RESET_ALL} "
                    f"(Stock: {producto[3]} | Precio: ${producto[4]:.2f})"
                )
                confirmacion = input("¿Confirmás eliminar este producto? (s/n): ").strip().lower()
                if confirmacion == "s":
                    eliminado = eliminar_producto(id_eliminar)
                    print(Fore.GREEN + f"Producto '{eliminado[1]}' eliminado correctamente.")
                else:
                    print(Fore.YELLOW + "Eliminación cancelada.")

    elif opcion == "6":
        print(Fore.CYAN + "\n--- Reporte de stock bajo ---")
        if len(listar_productos()) == 0:
            print(Fore.YELLOW + "Todavía no hay productos registrados en el inventario.")
        else:
            limite = pedir_entero_no_negativo("Mostrar productos con cantidad igual o menor a: ")
            bajos = obtener_productos_stock_bajo(limite)
            if len(bajos) == 0:
                print(Fore.YELLOW + f"No hay productos con stock igual o menor a {limite}.")
            else:
                print(Fore.YELLOW + f"\nProductos con stock <= {limite}:")
                mostrar_productos(bajos)

    elif opcion == "7":
        print(Fore.GREEN + "\n¡Gracias por usar el inventario de la artística! Hasta luego.")

    else:
        print(Fore.RED + "\nOpción no válida. Elige un número del 1 al 7.")