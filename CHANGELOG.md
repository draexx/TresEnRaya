# Changelog

Todos los cambios notables de este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto adhiere a [Versionado Semántico](https://semver.org/lang/es/).

## [2.1.1](https://github.com/draexx/TresEnRaya/compare/TresEnRaya-v2.1.0...TresEnRaya-v2.1.1) (2026-12-10)


### Documentation

* add release and license badges to README ([4d7e143](https://github.com/draexx/TresEnRaya/commit/4d7e143c5385bbf9e4a732271bc86c6944d03fbd))


### Continuous Integration

* allow manual dispatch of release-please workflow ([4d7e143](https://github.com/draexx/TresEnRaya/commit/4d7e143c5385bbf9e4a732271bc86c6944d03fbd))
* run unit tests on push and pull requests ([eb0b6ec](https://github.com/draexx/TresEnRaya/commit/eb0b6ece438b41bd096c3ed0bf5a37aeb030c88e))

## [2.1.0](https://github.com/draexx/TresEnRaya/compare/TresEnRaya-v2.0.0...TresEnRaya-v2.1.0) (2026-12-10)


### Features

* add CPU opponent with easy and hard difficulties ([9e77848](https://github.com/draexx/TresEnRaya/commit/9e77848762c0eb81e56dcec132f3517c981b1843))


### Documentation

* seed CHANGELOG.md with release history v1.0.0-v2.0.0 ([037b80c](https://github.com/draexx/TresEnRaya/commit/037b80cf2550816447685f514613319ccec67f73))
* update README for GUI, CPU mode and project structure ([74ffd63](https://github.com/draexx/TresEnRaya/commit/74ffd63f0b9fb5b63f4f750e64596e404d7146f8))


### Code Refactoring

* extract shared game logic into logic.py ([a17d439](https://github.com/draexx/TresEnRaya/commit/a17d4392239d7916095444b97128c75c26596407))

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
