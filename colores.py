"""
Módulo de colores para la terminal.

Intenta utilizar colorama si está instalada. Si no está disponible,
define las mismas variables con códigos ANSI, de modo que el programa
funcione igual (con colores en terminales compatibles) sin depender de
esa librería.
"""

try:
    from colorama import Fore, Style, init

    # strip=False mantiene los colores también cuando la salida no es una
    # terminal interactiva (por ejemplo, el panel de ejecución de un IDE).
    init(autoreset=True, strip=False)
    VERDE = Fore.GREEN
    ROJO = Fore.RED
    AMARILLO = Fore.YELLOW
    AZUL = Fore.CYAN
    BLANCO = Fore.WHITE
    RESET = Style.RESET_ALL
except ImportError:
    # Sin colorama: se usan códigos ANSI, compatibles con la mayoría
    # de las terminales actuales (Linux, macOS, Windows Terminal, VS Code).
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    AMARILLO = "\033[93m"
    AZUL = "\033[96m"
    BLANCO = "\033[97m"
    RESET = "\033[0m"
