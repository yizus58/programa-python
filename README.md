# programa-python

Fase 5 Evaluación Final POA. Curso Fundamentos de Programación (213022). UNAD.

## Problema 1. Sesiones de clientes

El programa guarda en una matriz las sesiones de varios clientes. Cada fila tiene el ID del cliente, la duración de la sesión en segundos y el número de clics.

Una función clasifica el nivel de compromiso de cada sesión:

- **Alto**: duración mayor a 180 segundos **y** más de 8 clics.
- **Bajo**: duración menor a 60 segundos **o** menos de 3 clics.
- **Medio**: cualquier otro caso.

Al final el programa recorre la matriz con un ciclo `for` y muestra un informe con el ID y la clasificación de cada cliente.

## Qué se usa

- Matriz (lista de listas) con 6 sesiones.
- Estructuras de control `if`, `elif` y `else` con los operadores `and` y `or`.
- Ciclo `for` para recorrer la matriz.
- Funciones `clasificar_compromiso(duracion, clics)` y `mostrar_informe(matriz)`.

## Cómo ejecutarlo

Necesitas Python 3 instalado. En la carpeta del proyecto ejecuta:

```
python sesiones_clientes.py
```

## Salida de ejemplo

```
=============================================
  INFORME DE COMPROMISO DE SESIONES
=============================================
ID Cliente  Duración (s)  Clics   Nivel
---------------------------------------------
C001        250           12      Alto
C002        45            10      Bajo
C003        120           5       Medio
C004        200           2       Bajo
C005        300           9       Alto
C006        90            4       Medio
---------------------------------------------
```

## Autor

Jesús David Cantor Pérez
