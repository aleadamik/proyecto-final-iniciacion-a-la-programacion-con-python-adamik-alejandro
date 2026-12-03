# Proyecto final - Iniciación a la Programación con Python - Adamik Alejandro

Sistema de Gestión de Inventario. Trabajo Final Integrador del curso
"Iniciación a la Programación con Python" (Talento Tech). Es una
aplicación de consola para manejar el stock de productos usando SQLite.

La idea fue resolver el CRUD completo sin agregar cosas que no vimos en
el curso: funciones, módulos, validaciones, `try/except` y consultas
parametrizadas.

## Cómo ejecutarlo

Necesitás Python 3. SQLite ya viene con Python, así que no hay que
instalar nada más.

```bash
cd inventario-tfi
python main.py
```

La primera vez se crea `inventario.db` automáticamente, con la tabla
`productos`. No hace falta crear la base a mano.

Si querés los colores con colorama (opcional):

```bash
python -m pip install --user colorama
```

Sin colorama el programa sigue funcionando. En ese caso usa códigos ANSI,
que se ven en la mayoría de las terminales actuales.

## Funcionalidades

El menú tiene estas opciones:

1. Registrar un producto nuevo.
2. Mostrar todos los productos.
3. Buscar por ID.
4. Buscar por nombre (coincidencia parcial).
5. Buscar por categoría (coincidencia parcial).
6. Actualizar un producto por ID.
7. Eliminar un producto por ID, con confirmación.
8. Reporte de productos con cantidad menor o igual a un límite.
9. Salir.

Al actualizar, si dejás un campo vacío se mantiene el valor anterior.
Para eliminar hay que confirmar con `S`; cualquier otra respuesta cancela.

## Archivos

- `main.py`: inicia la aplicación y abre el menú.
- `database.py`: crea la base y la tabla `productos`.
- `productos.py`: registro, consultas, actualizaciones, eliminación,
  validaciones y reporte.
- `menu.py`: menú principal.
- `colores.py`: colores con colorama o, si no está, con ANSI.
- `README.txt`: versión de la documentación incluida en la entrega.

## Base de datos

Tabla `productos`:

| Campo | Tipo | Restricciones |
|---|---|---|
| id | INTEGER | PRIMARY KEY AUTOINCREMENT |
| nombre | TEXT | NOT NULL |
| descripcion | TEXT | Opcional |
| cantidad | INTEGER | NOT NULL, CHECK (cantidad >= 0) |
| precio | REAL | NOT NULL, CHECK (precio >= 0) |
| categoria | TEXT | Opcional |

La base `inventario.db` no se sube al repositorio porque se genera al
ejecutar el programa.

## Validaciones y seguridad

- El nombre no puede estar vacío.
- La cantidad y el precio no pueden ser negativos.
- No se aceptan letras donde va un número, ni valores como `nan` o `inf`.
- Los ID tienen que ser enteros positivos.
- Todas las consultas usan `?`. No armo las consultas pegando el texto
  que escribe el usuario.
- Los errores de SQLite se manejan con `try/except` y las conexiones se
  cierran en `finally`.

## Limitaciones

- La búsqueda con `LIKE` no ignora mayúsculas/minúsculas en letras
  acentuadas. Por ejemplo, buscar `TECNOLOGÍA` no encuentra `Tecnología`.
- No se puede borrar la descripción o la categoría dejando el campo vacío
  en la actualización; el vacío se interpreta como "no cambiar".
- La ruta de `inventario.db` es relativa a la carpeta desde donde se
  ejecuta el programa. Lo normal es ejecutarlo desde `inventario-tfi`.
- El precio se guarda como `REAL`. Para el alcance del TP alcanza, aunque
  para un sistema real convendría guardar centavos o usar un tipo decimal.

## Estado

El proyecto cumple con lo pedido en la consigna: CRUD, búsquedas, reporte
de bajo stock, menú, persistencia, validaciones y consultas parametrizadas.
