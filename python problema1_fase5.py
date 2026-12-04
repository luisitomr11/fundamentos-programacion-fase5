# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 1
# Estudiante: Luis Eduardo Martínez Rodríguez
# ==============================================================================

def clasificar_compromiso(duracion_segundos, num_clics):
    """
    Calcula la clasificación de compromiso de una sesión según su duración y clics.
    """
    if duracion_segundos > 180 and num_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or num_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """
    Recorre la matriz de sesiones e imprime el informe de compromiso por cliente.
    """
    print("=" * 55)
    print("     INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 55)
    print(f"{'ID Cliente':<15} | {'Duración (s)':<14} | {'Clics':<8} | {'Compromiso'}")
    print("-" * 55)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamado a la función de clasificación
        nivel_compromiso = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<15} | {duracion:<14} | {clics:<8} | {nivel_compromiso}")

    print("=" * 55)


def main():
    # Matriz inicial: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Alto: > 180s y > 8 clics
        ["CLI-102", 45, 5],    # Bajo: < 60s
        ["CLI-103", 120, 6],   # Medio: ni Alto ni Bajo
        ["CLI-104", 190, 2],   # Bajo: < 3 clics
        ["CLI-105", 180, 9],   # Medio: duración es 180 (no > 180)
        ["CLI-106", 310, 15]   # Alto: > 180s y > 8 clics
    ]

    generar_informe(sesiones_clientes)


if __name__ == "__main__":
    main()