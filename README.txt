========================================================
PROYECTO FINAL - INICIACIÓN A LA PROGRAMACIÓN CON PYTHON
ADAMIK ALEJANDRO
========================================================

Sistema de Gestión de Inventario - Trabajo Final Integrador

DESCRIPCIÓN
-----------
Aplicación de consola desarrollada en Python que permite gestionar el
inventario de productos utilizando una base de datos SQLite local
(inventario.db). El sistema permite registrar, consultar, actualizar y
eliminar productos (operaciones CRUD), además de generar un reporte de
productos con bajo stock.

El proyecto está dividido en módulos para separar responsabilidades y
facilitar su lectura y mantenimiento.


REQUISITOS
----------
- Python 3 (con el módulo estándar sqlite3 incluido).
- SQLite no necesita instalarse por separado: viene con Python.
- Opcional: colorama, para mostrar colores en la terminal.
  Si no está instalada, se usan códigos ANSI, así que en la mayoría de
  las terminales los colores se ven igual.

  Instalación opcional de colorama:
      python -m pip install --user colorama


ESTRUCTURA DEL PROYECTO
-----------------------
inventario-tfi/
│
├── main.py         Punto de entrada. Inicializa la base y abre el menú.
├── database.py     Conexión a SQLite y creación de la tabla productos.
├── productos.py    CRUD, búsquedas, validaciones y reporte de bajo stock.
├── menu.py         Menú principal y llamada a cada funcionalidad.
├── colores.py      Uso opcional de colorama con funcionamiento alternativo.
├── inventario.db   Base de datos (se crea automáticamente).
└── README.txt      Este archivo.


EJECUCIÓN
---------
1. Abrir una terminal dentro de la carpeta inventario-tfi.
2. Ejecutar:
       python main.py
   (En algunos sistemas puede ser necesario usar python3 main.py)
3. La primera vez se crea automáticamente el archivo inventario.db
   con la tabla productos.
4. Usar el menú ingresando el número de la opción deseada.


FUNCIONALIDADES
---------------
1. Registrar nuevo producto.
2. Mostrar todos los productos.
3. Buscar un producto por su ID.
4. Buscar productos por nombre (búsqueda parcial).
5. Buscar productos por categoría (búsqueda parcial).
6. Actualizar un producto existente por ID.
   - Al presionar Enter en un campo se conserva el valor actual.
7. Eliminar un producto por ID, con confirmación previa (S/N).
8. Reporte de bajo stock según un límite de cantidad ingresado.
9. Salir del programa.

El menú permanece activo hasta elegir la opción Salir. Si se ingresa una
opción incorrecta, se muestra un mensaje de error y se vuelve al menú.


BASE DE DATOS
-------------
Archivo: inventario.db
Tabla: productos

  Campo        Tipo      Restricciones
  ------------------------------------------------------------
  id           INTEGER   PRIMARY KEY AUTOINCREMENT
  nombre       TEXT      NOT NULL
  descripcion  TEXT      Opcional
  cantidad     INTEGER   NOT NULL, CHECK (cantidad >= 0)
  precio       REAL      NOT NULL, CHECK (precio >= 0)
  categoria    TEXT      Opcional

La tabla se crea con CREATE TABLE IF NOT EXISTS, por lo que no se
duplica si ya existe. Los datos permanecen guardados al cerrar el
programa y se recuperan al volver a ejecutarlo.


VALIDACIONES
------------
- El nombre no puede quedar vacío.
- La cantidad debe ser un número entero mayor o igual a 0.
- El precio debe ser un número mayor o igual a 0.
- No se aceptan textos en campos numéricos ni valores como 'nan' o 'inf'.
- Los IDs deben ser números enteros positivos.
- Antes de eliminar se solicita confirmación.
- Las restricciones NOT NULL y CHECK de SQLite refuerzan las validaciones
  realizadas desde Python.


SEGURIDAD
---------
Todas las consultas SQL usan parámetros (?) en lugar de concatenar los
datos ingresados por el usuario. Esto evita la inyección SQL.


EJEMPLO DE USO
--------------
=== Menú de Gestión de Inventario ===
1. Registrar nuevo producto
...
9. Salir
Seleccioná una opción: 1

=== Registrar Nuevo Producto ===
Nombre: Lápiz
Descripción (opcional): Lápiz negro
Cantidad disponible: 10
Precio: 25.50
Categoría (opcional): Librería
[ÉXITO] Producto 'Lápiz' registrado correctamente.

En el reporte de bajo stock, si se ingresa el límite 5, se muestran los
productos cuya cantidad sea menor o igual a 5.


NOTAS
-----
- El proyecto utiliza principalmente módulos estándar de Python.
- No se utilizan frameworks, ORM, interfaces gráficas ni bases externas.
- Si se desea comenzar con el inventario vacío, se puede eliminar el
  archivo inventario.db; se volverá a crear al ejecutar main.py.
- Si colorama no está instalada, se usan códigos ANSI. En terminales que
  no los soporten, los mensajes se muestran sin colores.
