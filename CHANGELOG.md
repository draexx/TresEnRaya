# Changelog

Todos los cambios notables de este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto adhiere a [Versionado Semántico](https://semver.org/lang/es/).

## [2.0.0] - 2025-09-19

### Añadido
- Primera versión con interfaz gráfica de escritorio (`main_gui.py`) desarrollada con **Tkinter** (sin dependencias externas).
- Tablero interactivo de botones `3x3`, indicador visual del turno activo y botón para reiniciar partida.
- Se mantiene disponible la versión de consola (`main_console.py`).

## [1.2.1] - 2025-07-10

### Corregido
- Limpieza automática de la terminal (`cls` en Windows / `clear` en Linux/macOS) antes de dibujar cada jugada, simulando un refresco visual limpio del tablero en lugar de repetirlo hacia abajo.

## [1.2.0] - 2025-07-09

### Añadido
- Soporte para nombres personalizados de los jugadores en la clase `Ficha`.
- Selector de cantidad de partidas por sesión (`solicitar_numero_partidas`).
- Sistema de puntuación acumulada (victorias por jugador y empates) y anuncio del ganador general al finalizar la serie.

## [1.1.0] - 2025-07-03

### Cambiado
- Refactorización de la estructura interna del tablero: se reemplaza el diccionario plano por una **matriz bidimensional `3x3`** con mapeo de posiciones.
- Validación de jugadas encapsulada en un bucle `while` dentro de `modificar_tablero` para manejar entradas inválidas o casillas ocupadas sin interrumpir el turno.

### Corregido
- Detección exacta de empates al alcanzar los 9 movimientos válidos.

## [1.0.0] - 2023-06-12

### Añadido
- Versión inicial del juego **Tres en Raya** ejecutado en terminal para 2 jugadores locales.
- Sistema de coordenadas de texto (`SI`, `SC`, `SD`, `CI`, `CC`, `CD`, `II`, `IC`, `ID`) mapeadas en un diccionario plano.
- Detección básica de líneas ganadoras (horizontales, verticales y diagonales).

[2.0.0]: https://github.com/draexx/TresEnRaya/releases/tag/v2.0.0
[1.2.1]: https://github.com/draexx/TresEnRaya/releases/tag/v1.2.1
[1.2.0]: https://github.com/draexx/TresEnRaya/releases/tag/v1.2.0
[1.1.0]: https://github.com/draexx/TresEnRaya/releases/tag/v1.1.0
[1.0.0]: https://github.com/draexx/TresEnRaya/releases/tag/v1.0.0
