"""
Menú principal de la aplicación.

Muestra las opciones, recibe la elección del usuario y llama a la
función correspondiente del módulo productos.
"""

from colores import AZUL, VERDE, ROJO, BLANCO, RESET
from productos import (
    registrar_producto,
    mostrar_todos,
    buscar_por_id,
    buscar_por_nombre,
    buscar_por_categoria,
    actualizar_producto,
    eliminar_producto,
    reporte_bajo_stock,
)


def menu():
    """Ejecuta el menú principal hasta que el usuario elige salir."""
    while True:
        print(AZUL + "\n=== Menú de Gestión de Inventario ===" + RESET)
        print(BLANCO + "1. Registrar nuevo producto" + RESET)
        print(BLANCO + "2. Mostrar todos los productos" + RESET)
        print(BLANCO + "3. Buscar producto por ID" + RESET)
        print(BLANCO + "4. Buscar productos por nombre" + RESET)
        print(BLANCO + "5. Buscar productos por categoría" + RESET)
        print(BLANCO + "6. Actualizar producto" + RESET)
        print(BLANCO + "7. Eliminar producto" + RESET)
        print(BLANCO + "8. Reporte de bajo stock" + RESET)
        print(BLANCO + "9. Salir" + RESET)

        try:
            opcion = input(AZUL + "Seleccioná una opción: " + RESET).strip()
        except (EOFError, KeyboardInterrupt):
            # Salida ordenada si se cierra la entrada o se presiona Ctrl+C.
            print(VERDE + "\nSaliendo del sistema..." + RESET)
            break

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            mostrar_todos()
        elif opcion == "3":
            buscar_por_id()
        elif opcion == "4":
            buscar_por_nombre()
        elif opcion == "5":
            buscar_por_categoria()
        elif opcion == "6":
            actualizar_producto()
        elif opcion == "7":
            eliminar_producto()
        elif opcion == "8":
            reporte_bajo_stock()
        elif opcion == "9":
            print(VERDE + "\nGracias por usar el sistema. ¡Hasta luego!" + RESET)
            break
        else:
            print(ROJO + "[ERROR] Opción no válida. Intentá nuevamente." + RESET)
