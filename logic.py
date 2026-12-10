import random

"""Lógica compartida del juego Tres en Raya.

Contiene las reglas del juego sin dependencia de ninguna interfaz
(consola o GUI). Ambas interfaces (main_console.py, main_gui.py)
deben usar estas clases para no duplicar lógica.
"""

POSICIONES = {
    "SI": (0, 0), "SC": (0, 1), "SD": (0, 2),
    "CI": (1, 0), "CC": (1, 1), "CD": (1, 2),
    "II": (2, 0), "IC": (2, 1), "ID": (2, 2),
}


def posicion_desde_codigo(codigo):
    """Convierte un código tipo 'CC' en una tupla (fila, columna).

    Lanza ValueError si el código no es válido.
    """
    clave = codigo.strip().upper()
    if clave not in POSICIONES:
        raise ValueError(f"Posición inválida: {codigo!r}")
    return POSICIONES[clave]


class Tablero:
    """Tablero 3x3. Las posiciones se manejan como tuplas (fila, columna)."""

    def __init__(self):
        self.tablero_interno = [[" " for _ in range(3)] for _ in range(3)]

    def movimiento_valido(self, fila, columna):
        return self.tablero_interno[fila][columna] == " "

    def registro_movimiento(self, fila, columna, tipo):
        if self.movimiento_valido(fila, columna):
            self.tablero_interno[fila][columna] = tipo
            return True
        return False

    def casilla(self, fila, columna):
        return self.tablero_interno[fila][columna]

    def ganador(self, jugador):
        jugador_tipo = jugador.tipo
        # Comprobación de filas
        for fila in self.tablero_interno:
            if all(s == jugador_tipo for s in fila):
                return True
        # Comprobación de columnas
        for col in range(3):
            if all(self.tablero_interno[fila][col] == jugador_tipo for fila in range(3)):
                return True
        # Comprobación de diagonales
        if all(self.tablero_interno[i][i] == jugador_tipo for i in range(3)):
            return True
        if all(self.tablero_interno[i][2 - i] == jugador_tipo for i in range(3)):
            return True
        return False

    def is_full(self):
        return all(
            self.tablero_interno[fila][col] != " "
            for fila in range(3)
            for col in range(3)
        )


class Ficha:
    """Jugador humano. `elegir_movimiento` devuelve None para indicar
    que la interfaz debe solicitar la posición al usuario.

    Para un jugador CPU basta con crear una subclase que sobrescriba
    `elegir_movimiento` y devuelva una tupla (fila, columna), y marcar
    `es_maquina = True` para que las interfaces sepan que no deben
    pedir input al usuario.
    """

    es_maquina = False

    def __init__(self, tipo, nombre=""):
        self.tipo = tipo
        self.nombre = nombre if nombre else f"Jugador {tipo}"

    def __str__(self):
        return self.nombre

    def elegir_movimiento(self, tablero):
        return None


class Juego:
    """Agrupa los dos jugadores y el tablero de una sesión."""

    def __init__(self, jugador1=None, jugador2=None):
        self.jugador1 = jugador1 or Ficha("X")
        self.jugador2 = jugador2 or Ficha("O")
        self.tablero = Tablero()

    def cambiar_turno(self, ficha):
        return self.jugador2 if ficha is self.jugador1 else self.jugador1

    def ganador_juego(self, jugador):
        return self.tablero.ganador(jugador)

    def nueva_partida(self):
        self.tablero = Tablero()
        return Partida(self)



class Partida:
    """Máquina de estados de una partida individual.

    Estados posibles de `estado`:
      - "en_curso": la partida sigue.
      - "victoria": alguien ganó (`ganador` apunta a su Ficha).
      - "empate": tablero lleno sin ganador.
      - "movimiento_invalido": el último `paso` no se aplicó.
      - "esperando_jugador": el jugador actual debe indicar su
        movimiento (caso típico de jugadores humanos / CPU pendiente).
    """

    def __init__(self, juego):
        self.juego = juego
        self.jugador_actual = juego.jugador1
        self.estado = "en_curso"
        self.ganador = None
        self.movimientos = 0

    def paso(self, posicion=None):
        """Avanza un movimiento.

        `posicion` es una tupla (fila, columna). Si es None, se delega
        en `jugador_actual.elegir_movimiento(tablero)` (útil para CPU);
        si este devuelve None, el estado queda en "esperando_jugador".
        """
        if self.estado in ("victoria", "empate"):
            return self.estado

        if posicion is None:
            posicion = self.jugador_actual.elegir_movimiento(self.juego.tablero)
            if posicion is None:
                self.estado = "esperando_jugador"
                return self.estado

        fila, columna = posicion
        if not self.juego.tablero.registro_movimiento(
            fila, columna, self.jugador_actual.tipo
        ):
            self.estado = "movimiento_invalido"
            return self.estado

        self.movimientos += 1
        self.estado = "en_curso"

        if self.juego.ganador_juego(self.jugador_actual):
            self.estado = "victoria"
            self.ganador = self.jugador_actual
        elif self.juego.tablero.is_full():
            self.estado = "empate"
        else:
            self.jugador_actual = self.juego.cambiar_turno(self.jugador_actual)

        return self.estado


class FichaCPU(Ficha):
    """Jugador controlado por la máquina.

    `dificultad="facil"` elige una casilla al azar; `"dificil"` usa
    minimax con poda alfa-beta (juego imposible de ganar).
    """

    es_maquina = True

    def __init__(self, tipo, nombre="CPU", dificultad="dificil"):
        super().__init__(tipo, nombre)
        self.dificultad = dificultad
        self.rival_tipo = "O" if tipo == "X" else "X"

    def elegir_movimiento(self, tablero):
        libres = [
            (fila, col)
            for fila in range(3)
            for col in range(3)
            if tablero.movimiento_valido(fila, col)
        ]
        if not libres:
            return None
        if self.dificultad == "facil":
            return random.choice(libres)
        return self._mejor_movimiento(tablero, libres)

    def _mejor_movimiento(self, tablero, libres):
        mejor_score = -float("inf")
        mejores = []
        for fila, col in libres:
            t = [fila_tablero[:] for fila_tablero in tablero.tablero_interno]
            t[fila][col] = self.tipo
            score = self._minimax(t, False, 0, -float("inf"), float("inf"))
            if score > mejor_score:
                mejor_score = score
                mejores = [(fila, col)]
            elif score == mejor_score:
                mejores.append((fila, col))
        return random.choice(mejores)

    def _minimax(self, t, turno_cpu, profundidad, alfa, beta):
        if self._gana(t, self.tipo):
            return 10 - profundidad
        if self._gana(t, self.rival_tipo):
            return profundidad - 10
        if self._lleno(t):
            return 0

        turno = self.tipo if turno_cpu else self.rival_tipo
        mejor = -float("inf") if turno_cpu else float("inf")

        for fila in range(3):
            for col in range(3):
                if t[fila][col] == " ":
                    t[fila][col] = turno
                    score = self._minimax(t, not turno_cpu, profundidad + 1, alfa, beta)
                    t[fila][col] = " "
                    if turno_cpu:
                        mejor = max(mejor, score)
                        alfa = max(alfa, mejor)
                    else:
                        mejor = min(mejor, score)
                        beta = min(beta, mejor)
                    if beta <= alfa:
                        return mejor
        return mejor

    @staticmethod
    def _gana(t, tipo):
        for fila in t:
            if all(s == tipo for s in fila):
                return True
        for col in range(3):
            if all(t[fila][col] == tipo for fila in range(3)):
                return True
        if all(t[i][i] == tipo for i in range(3)):
            return True
        if all(t[i][2 - i] == tipo for i in range(3)):
            return True
        return False

    @staticmethod
    def _lleno(t):
        return all(t[fila][col] != " " for fila in range(3) for col in range(3))
