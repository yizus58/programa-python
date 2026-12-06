# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Estudiante: Jesús David Cantor Pérez
# Problema 1: clasificar el nivel de compromiso de las sesiones de clientes

# Matriz de sesiones. Cada fila es:
# [ID del cliente, duración de la sesión en segundos, número de clics]
sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 10],
    ["C003", 120, 5],
    ["C004", 200, 2],
    ["C005", 300, 9],
    ["C006", 90, 4],
]


def clasificar_compromiso(duracion, clics):
    """Recibe la duración y los clics de una sesión y devuelve su nivel de compromiso."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el ID de cada cliente con su clasificación."""
    print("=" * 45)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<12}{'Duración (s)':<14}{'Clics':<8}{'Nivel'}")
    print("-" * 45)

    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:<14}{clics:<8}{nivel}")

    print("-" * 45)


# Programa principal
mostrar_informe(sesiones)
