"""
Punto de entrada de la aplicación.

Inicializa la base de datos y ejecuta el menú principal.
"""

from colores import AZUL, RESET
from database import crear_tabla
from menu import menu


def main():
    """Inicia la aplicación creando la base de datos y mostrando el menú."""
    print(AZUL + "=== Sistema de Gestión de Inventario ===" + RESET)
    crear_tabla()
    menu()


main()
