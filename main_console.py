import os

from logic import Ficha, FichaCPU, Juego, posicion_desde_codigo

# Press Mays+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def imprimir_tablero(partida):
    # Clear the terminal screen
    os.system('cls' if os.name == 'nt' else 'clear')
    for fila in partida.juego.tablero.tablero_interno:
        print("|".join(fila))
        print("-+" * 2 + "-")


def imprimir_jugada_valida():
    print("""
        SI - Superior Izquierda | SC - Superior Centro | SD - Superior Derecho
        CI
        II - Inferior Izquierdo | IC - Inferior Centro""")


def solicitar_nombres_jugadores():
    nombre_j1 = input("Ingrese el nombre para el Jugador X (o presione Enter para 'Jugador X'): ")
    nombre_j2 = input("Ingrese el nombre para el Jugador O (o presione Enter para 'Jugador O'): ")
    return nombre_j1, nombre_j2


def solicitar_modo_juego():
    while True:
        opcion = input("¿Contra quién deseas jugar? [1] Otro jugador  [2] CPU: ").strip()
        if opcion == "1":
            return "humano"
        if opcion == "2":
            return "cpu"
        print("Opción inválida. Ingresa 1 o 2.")


def solicitar_dificultad_cpu():
    while True:
        opcion = input("Dificultad de la CPU [1] Fácil  [2] Difícil: ").strip()
        if opcion == "1":
            return "facil"
        if opcion == "2":
            return "dificil"
        print("Opción inválida. Ingresa 1 o 2.")


def solicitar_numero_partidas():
    while True:
        try:
            num_partidas = int(input("¿Cuántas partidas desean jugar?: "))
            if num_partidas > 0:
                return num_partidas
            else:
                print("Por favor, ingrese un número mayor que cero.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")


def jugar_una_partida(partida):
    imprimir_jugada_valida()

    while partida.estado not in ("victoria", "empate"):
        imprimir_tablero(partida)

        if partida.jugador_actual.es_maquina:
            partida.paso()
            continue

        print(f"Turno del {partida.jugador_actual}")
        while True:
            posicion_str = input("¿Cuál es tu movimiento? (ej. SI, CC, ID): ").upper()
            try:
                posicion = posicion_desde_codigo(posicion_str)
            except ValueError:
                print("Posición no reconocida. Use códigos como SI, CC, ID.")
                continue

            estado = partida.paso(posicion)
            if estado == "movimiento_invalido":
                print("Movimiento inválido o la casilla ya está ocupada.")
                continue
            break

    imprimir_tablero(partida)
    if partida.estado == "victoria":
        print(f"¡Felicidades {partida.ganador}! Has ganado la partida.")
    else:
        print("La partida ha terminado en empate.")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print("¡Bienvenido a Tres en Raya!")
    modo = solicitar_modo_juego()

    if modo == "cpu":
        nombre_j1 = input("Ingrese tu nombre (o presione Enter para 'Jugador X'): ")
        dificultad = solicitar_dificultad_cpu()
        juego = Juego(Ficha("X", nombre_j1), FichaCPU("O", "CPU", dificultad))
        print(f"Jugarás como X contra la CPU ({dificultad}). ¡Buena suerte!")
    else:
        nombre_j1, nombre_j2 = solicitar_nombres_jugadores()
        juego = Juego(Ficha("X", nombre_j1), Ficha("O", nombre_j2))

    num_partidas_total = solicitar_numero_partidas()

    puntuacion = {juego.jugador1.nombre: 0, juego.jugador2.nombre: 0, "empates": 0}

    for i in range(num_partidas_total):
        print(f"\n--- Partida {i + 1} de {num_partidas_total} ---")
        partida = juego.nueva_partida()
        jugar_una_partida(partida)

        if partida.estado == "victoria":
            puntuacion[partida.ganador.nombre] += 1
        else:
            puntuacion["empates"] += 1

        print("\nPuntuación actual:")
        for nombre, puntos in puntuacion.items():
            if nombre != "empates":
                print(f"{nombre}: {puntos} victorias")
        print(f"Empates: {puntuacion['empates']}")

    print("\n--- ¡Juego Terminado! ---")
    print("Puntuación final:")
    # Determinar el ganador general o si fue empate general
    punt_j1 = puntuacion[juego.jugador1.nombre]
    punt_j2 = puntuacion[juego.jugador2.nombre]

    if punt_j1 > punt_j2:
        print(f"¡{juego.jugador1.nombre} es el ganador general con {punt_j1} victorias!")
    elif punt_j2 > punt_j1:
        print(f"¡{juego.jugador2.nombre} es el ganador general con {punt_j2} victorias!")
    else:
        print(f"¡El juego ha terminado en un empate general con {punt_j1} victorias cada uno!")

    for nombre, puntos in puntuacion.items():
        if nombre != "empates":
            print(f"{nombre}: {puntos} victorias")
    print(f"Empates: {puntuacion['empates']}")


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
