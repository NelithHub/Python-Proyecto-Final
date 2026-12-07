# Inventario de Artística

Este es mi proyecto final para el curso: un sistema de inventario en consola para una artística, hecho en Python y guardado en una base de datos SQLite.

## ¿Cuál es el archivo principal?

El archivo principal es **`proyecto.py`**. Ahí está todo el código ordenado por partes (base de datos, pedir datos, mostrar cosas y el menú principal).

También está **`inventario.db`**, donde se guardan los productos (ya tiene algunos cargados para probar). Si no existe, el programa lo crea solo cuando lo abrís.

## ¿Qué hace el programa?

1. **Agregar producto**: carga un producto nuevo y revisa que no falte lo obligatorio y que cantidad y precio sean números válidos.
2. **Mostrar productos**: muestra todos los productos que hay cargados.
3. **Buscar producto**: deja buscar por **ID**, por **nombre** o por **categoría**.
4. **Actualizar producto**: edita un producto eligiendo su **ID** (si apretás Enter sin escribir nada, deja lo que ya estaba; también deja poner stock en `0`).
5. **Eliminar producto**: borra un producto por **ID** pidiendo confirmación antes.
6. **Reporte de stock bajo**: te pregunta un número y te muestra los productos que tienen esa cantidad o menos.
7. **Salir**: cierra el programa.
