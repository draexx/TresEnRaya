# TresEnRaya (Tic-Tac-Toe)

[![Release](https://img.shields.io/github/v/release/draexx/TresEnRaya)](https://github.com/draexx/TresEnRaya/releases)
[![License](https://img.shields.io/github/license/draexx/TresEnRaya)](LICENSE)
[![Tests](https://github.com/draexx/TresEnRaya/actions/workflows/tests.yml/badge.svg)](https://github.com/draexx/TresEnRaya/actions/workflows/tests.yml)
[![Codacy Badge](https://app.codacy.com/project/badge/Grade/5a4ef735f2ff46e6a4c6b4227d0c4816)](https://app.codacy.com/gh/draexx/TresEnRaya/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade)

Juego de Tres en Raya (Tic-Tac-Toe) implementado en Python, con dos interfaces: **consola** e **interfaz gráfica** (tkinter). La lógica del juego está centralizada en un único módulo compartido por ambas.

## Modos de juego

- **Dos jugadores**: ambos humanos, por turnos.
- **Contra CPU**: juegas como X contra la computadora (O), con dos dificultades:
  - **Fácil**: la CPU elige movimientos al azar.
  - **Difícil**: la CPU usa minimax (juego imposible de ganar; como mucho empatas).

## Requisitos

- Python 3.8+ (sin dependencias externas; la GUI usa `tkinter`, incluido en la mayoría de instalaciones de Python).

## Cómo ejecutar

```bash
# Interfaz de consola
python3 main_console.py

# Interfaz gráfica
python3 main_gui.py
```

### Consola

Al iniciar, el juego pregunta el modo de juego y, si eliges CPU, la dificultad. En modo de dos jugadores también solicita los nombres de ambos jugadores y el número de partidas de la sesión, mostrando la puntuación acumulada.

Los movimientos se ingresan con abreviaturas de casilla:

```text
SI SC SD
CI CC CD
II IC ID
```

Por ejemplo, `CC` marca la casilla central.

### Interfaz gráfica

Muestra una pantalla inicial para elegir modo y dificultad, y luego un tablero 3×3 con botones. Incluye marcador de turno, aviso de victoria/empate, botón "Jugar de Nuevo" y "Menú" para volver a la configuración.

## Estructura del proyecto

```text
TresEnRaya/
├── logic.py           # Lógica compartida: Tablero, Ficha, FichaCPU, Juego, Partida
├── main_console.py    # Interfaz de consola
├── main_gui.py        # Interfaz gráfica (tkinter)
├── tests/
│   └── test_logic.py  # Tests unitarios de la lógica (python3 -m unittest discover -s tests)
└── ...
```

### Clases principales (`logic.py`)

- **`Tablero`**: estado del tablero 3×3. Posiciones como tuplas `(fila, columna)`; métodos `movimiento_valido`, `registro_movimiento`, `casilla`, `ganador`, `is_full`.
- **`Ficha`**: jugador humano (`tipo` X/O, `nombre`). `elegir_movimiento()` devuelve `None` para que la interfaz pida la posición.
- **`FichaCPU`**: subclase de `Ficha` con `es_maquina = True`. Implementa `elegir_movimiento()` con estrategia aleatoria (fácil) o minimax con poda alfa-beta (difícil).
- **`Juego`**: agrupa dos `Ficha` y el `Tablero`; `nueva_partida()` reinicia y devuelve una `Partida`.
- **`Partida`**: máquina de estados de una partida. `paso(posicion)` avanza un movimiento y devuelve el estado: `en_curso`, `victoria`, `empate`, `movimiento_invalido` o `esperando_jugador`.

Ambas interfaces consumen la misma API: la consola convierte códigos (`CC` → `(1,1)`) con `posicion_desde_codigo()`, y la GUI pasa tuplas directamente. Para agregar un jugador CPU en una interfaz nueva solo hace falta construir el `Juego` con `FichaCPU`.

## Tests

```bash
python3 -m unittest discover -s tests
```

## Descripción del juego

El Tres en Raya es un juego de lápiz y papel entre dos jugadores que marcan alternadamente los espacios de un tablero de 3×3. Un jugador gana al conseguir una línea de tres símbolos (horizontal, vertical o diagonal). Si todas las casillas se llenan sin línea, el juego termina en empate.

¡Diviértete jugando!
