"""
Funciones de gestión de productos.

Incluye el registro, las consultas, la actualización, la eliminación y
el reporte de bajo stock. Todas las consultas usan parámetros (?) para
evitar la inyección SQL.
"""

import math
import sqlite3

from colores import AZUL, VERDE, ROJO, AMARILLO, BLANCO, RESET
from database import NOMBRE_BD


def validar_entero_no_negativo(valor):
    """Devuelve el entero si es válido (>= 0); si no, devuelve None."""
    try:
        numero = int(valor)
    except ValueError:
        return None

    if numero < 0:
        return None

    return numero


def validar_precio(valor):
    """Devuelve el precio si es un número válido (>= 0); si no, None."""
    try:
        numero = float(valor)
    except ValueError:
        return None

    # Rechaza valores especiales como 'nan' o 'inf'.
    if not math.isfinite(numero) or numero < 0:
        return None

    return numero


def pedir_texto_obligatorio(mensaje):
    """Pide un texto y no permite que quede vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print(ROJO + "[ERROR] Este dato es obligatorio." + RESET)


def pedir_cantidad(mensaje):
    """Pide una cantidad entera no negativa hasta obtener un valor válido."""
    while True:
        valor = input(mensaje).strip()
        numero = validar_entero_no_negativo(valor)
        if numero is not None:
            return numero
        print(ROJO + "[ERROR] La cantidad debe ser un número entero mayor o igual a 0." + RESET)


def pedir_precio(mensaje):
    """Pide un precio numérico no negativo hasta obtener un valor válido."""
    while True:
        valor = input(mensaje).strip()
        numero = validar_precio(valor)
        if numero is not None:
            return numero
        print(ROJO + "[ERROR] El precio debe ser un número mayor o igual a 0." + RESET)


def pedir_id(mensaje):
    """Pide un ID entero positivo hasta obtener un valor válido."""
    while True:
        valor = input(mensaje).strip()
        numero = validar_entero_no_negativo(valor)
        if numero is not None and numero > 0:
            return numero
        print(ROJO + "[ERROR] El ID debe ser un número entero positivo." + RESET)


def pedir_cantidad_opcional(mensaje, valor_actual):
    """Permite conservar la cantidad actual si se presiona Enter."""
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            return valor_actual

        numero = validar_entero_no_negativo(valor)
        if numero is not None:
            return numero
        print(ROJO + "[ERROR] La cantidad debe ser un número entero mayor o igual a 0." + RESET)


def pedir_precio_opcional(mensaje, valor_actual):
    """Permite conservar el precio actual si se presiona Enter."""
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            return valor_actual

        numero = validar_precio(valor)
        if numero is not None:
            return numero
        print(ROJO + "[ERROR] El precio debe ser un número mayor o igual a 0." + RESET)


def mostrar_productos(productos):
    """Imprime una lista de productos de forma ordenada y legible."""
    for producto in productos:
        descripcion = producto[2] if producto[2] else "-"
        categoria = producto[5] if producto[5] else "-"
        print(BLANCO + f"ID: {producto[0]} | Nombre: {producto[1]} | "
              f"Descripción: {descripcion} | Cantidad: {producto[3]} | "
              f"Precio: ${producto[4]:.2f} | Categoría: {categoria}" + RESET)


def registrar_producto():
    """Solicita los datos y registra un producto nuevo en la base de datos."""
    print(AZUL + "\n=== Registrar Nuevo Producto ===" + RESET)

    nombre = pedir_texto_obligatorio("Nombre: ")
    descripcion = input("Descripción (opcional): ").strip()
    cantidad = pedir_cantidad("Cantidad disponible: ")
    precio = pedir_precio("Precio: ")
    categoria = input("Categoría (opcional): ").strip()

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))

        conexion.commit()
        print(VERDE + f"[ÉXITO] Producto '{nombre}' registrado correctamente." + RESET)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo registrar el producto: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()


def mostrar_todos():
    """Muestra todos los productos registrados."""
    print(AZUL + "\n=== Lista de Productos ===" + RESET)

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            ORDER BY id
        """)
        productos = cursor.fetchall()

        if not productos:
            print(AMARILLO + "[INFO] No hay productos registrados." + RESET)
            return

        mostrar_productos(productos)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudieron consultar los productos: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()


def buscar_por_id():
    """Busca un producto por su ID y muestra sus datos."""
    print(AZUL + "\n=== Buscar Producto por ID ===" + RESET)

    id_producto = pedir_id("ID del producto: ")

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE id = ?
        """, (id_producto,))
        producto = cursor.fetchone()

        if producto is None:
            print(AMARILLO + f"[INFO] No existe un producto con ID {id_producto}." + RESET)
            return

        mostrar_productos([producto])

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo realizar la búsqueda: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()


def buscar_por_nombre():
    """Busca productos cuyo nombre contenga el texto ingresado."""
    print(AZUL + "\n=== Buscar Productos por Nombre ===" + RESET)

    texto = pedir_texto_obligatorio("Nombre a buscar: ")

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE nombre LIKE ?
            ORDER BY nombre
        """, (f"%{texto}%",))
        productos = cursor.fetchall()

        if not productos:
            print(AMARILLO + f"[INFO] No se encontraron productos con '{texto}'." + RESET)
            return

        mostrar_productos(productos)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo realizar la búsqueda: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()


def buscar_por_categoria():
    """Busca productos cuya categoría contenga el texto ingresado."""
    print(AZUL + "\n=== Buscar Productos por Categoría ===" + RESET)

    texto = pedir_texto_obligatorio("Categoría a buscar: ")

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE categoria LIKE ?
            ORDER BY categoria, nombre
        """, (f"%{texto}%",))
        productos = cursor.fetchall()

        if not productos:
            print(AMARILLO + f"[INFO] No se encontraron productos en la categoría '{texto}'." + RESET)
            return

        mostrar_productos(productos)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo realizar la búsqueda: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()


def actualizar_producto():
    """Modifica un producto existente. Los campos vacíos conservan su valor."""
    print(AZUL + "\n=== Actualizar Producto ===" + RESET)

    id_producto = pedir_id("ID del producto a modificar: ")

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE id = ?
        """, (id_producto,))
        producto = cursor.fetchone()

        if producto is None:
            print(AMARILLO + f"[INFO] No existe un producto con ID {id_producto}." + RESET)
            return

        print(VERDE + "\nDatos actuales:" + RESET)
        mostrar_productos([producto])
        print(AMARILLO + "Presioná Enter para conservar el valor actual." + RESET)

        nombre = input(f"Nombre [{producto[1]}]: ").strip() or producto[1]
        descripcion = input(f"Descripción [{producto[2] or '-'}]: ").strip() or producto[2]
        cantidad = pedir_cantidad_opcional(f"Cantidad [{producto[3]}]: ", producto[3])
        precio = pedir_precio_opcional(f"Precio [{producto[4]:.2f}]: ", producto[4])
        categoria = input(f"Categoría [{producto[5] or '-'}]: ").strip() or producto[5]

        cursor.execute("""
            UPDATE productos
            SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
            WHERE id = ?
        """, (nombre, descripcion, cantidad, precio, categoria, id_producto))

        conexion.commit()
        print(VERDE + f"[ÉXITO] Producto con ID {id_producto} actualizado correctamente." + RESET)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo actualizar el producto: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()


def eliminar_producto():
    """Elimina un producto previa confirmación del usuario."""
    print(AZUL + "\n=== Eliminar Producto ===" + RESET)

    id_producto = pedir_id("ID del producto a eliminar: ")

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE id = ?
        """, (id_producto,))
        producto = cursor.fetchone()

        if producto is None:
            print(AMARILLO + f"[INFO] No existe un producto con ID {id_producto}." + RESET)
            return

        print(VERDE + "\nProducto encontrado:" + RESET)
        mostrar_productos([producto])

        confirmacion = input(
            AMARILLO + f"¿Confirmás la eliminación de '{producto[1]}'? (S/N): " + RESET
        ).strip().lower()

        if confirmacion != "s":
            print(VERDE + "[CANCELADO] La eliminación no se realizó." + RESET)
            return

        cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        conexion.commit()
        print(VERDE + f"[ÉXITO] Producto '{producto[1]}' eliminado correctamente." + RESET)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo eliminar el producto: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()


def reporte_bajo_stock():
    """Muestra los productos con cantidad menor o igual al límite indicado."""
    print(AZUL + "\n=== Reporte de Bajo Stock ===" + RESET)

    limite = pedir_cantidad("Cantidad límite: ")

    conexion = None

    try:
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, descripcion, cantidad, precio, categoria
            FROM productos
            WHERE cantidad <= ?
            ORDER BY cantidad, nombre
        """, (limite,))
        productos = cursor.fetchall()

        if not productos:
            print(AMARILLO + f"[INFO] No hay productos con cantidad menor o igual a {limite}." + RESET)
            return

        print(VERDE + f"Productos con cantidad menor o igual a {limite}:" + RESET)
        mostrar_productos(productos)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo generar el reporte: {e}" + RESET)

    finally:
        if conexion is not None:
            conexion.close()
