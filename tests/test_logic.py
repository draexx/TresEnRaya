import random
import unittest

from logic import Ficha, FichaCPU, Juego, Tablero, posicion_desde_codigo


class TestPosiciones(unittest.TestCase):
    def test_codigo_valido(self):
        self.assertEqual(posicion_desde_codigo("CC"), (1, 1))
        self.assertEqual(posicion_desde_codigo(" si "), (0, 0))
        self.assertEqual(posicion_desde_codigo("ID"), (2, 2))

    def test_codigo_invalido(self):
        with self.assertRaises(ValueError):
            posicion_desde_codigo("XX")
        with self.assertRaises(ValueError):
            posicion_desde_codigo("")


class TestTablero(unittest.TestCase):
    def test_movimiento_valido_e_invalido(self):
        t = Tablero()
        self.assertTrue(t.movimiento_valido(0, 0))
        t.registro_movimiento(0, 0, "X")
        self.assertFalse(t.movimiento_valido(0, 0))
        self.assertEqual(t.casilla(0, 0), "X")

    def test_registro_en_casilla_ocupada_falla(self):
        t = Tablero()
        self.assertTrue(t.registro_movimiento(1, 1, "O"))
        self.assertFalse(t.registro_movimiento(1, 1, "X"))

    def test_is_full(self):
        t = Tablero()
        self.assertFalse(t.is_full())
        for f in range(3):
            for c in range(3):
                t.registro_movimiento(f, c, "X")
        self.assertTrue(t.is_full())


class TestPartida(unittest.TestCase):
    def test_victoria_horizontal(self):
        j = Juego(Ficha("X", "Ana"), Ficha("O", "Beto"))
        p = j.nueva_partida()
        for pos in [(0, 0), (1, 0), (0, 1), (1, 2), (0, 2)]:
            est = p.paso(pos)
        self.assertEqual(est, "victoria")
        self.assertIs(p.ganador, j.jugador1)

    def test_victoria_dificil_para_cpu(self):
        """La CPU difícil (O) nunca debe perder contra X aleatorio."""
        cpu = FichaCPU("O", "CPU", "dificil")
        for _ in range(100):
            j = Juego(Ficha("X"), cpu)
            p = j.nueva_partida()
            while p.estado == "en_curso":
                if p.jugador_actual.es_maquina:
                    p.paso()
                else:
                    libres = [
                        (f, c)
                        for f in range(3)
                        for c in range(3)
                        if j.tablero.movimiento_valido(f, c)
                    ]
                    p.paso(random.choice(libres))
            if p.estado == "victoria":
                self.assertIs(p.ganador, cpu)

    def test_empate(self):
        j = Juego()
        p = j.nueva_partida()
        seq = [(0, 0), (0, 1), (1, 2), (2, 2), (2, 0), (1, 0), (0, 2), (1, 1), (2, 1)]
        for pos in seq:
            est = p.paso(pos)
        self.assertEqual(est, "empate")

    def test_movimiento_invalido_no_avanza(self):
        j = Juego()
        p = j.nueva_partida()
        self.assertEqual(p.paso((0, 0)), "en_curso")
        self.assertEqual(p.paso((0, 0)), "movimiento_invalido")
        self.assertEqual(p.jugador_actual, j.jugador2)
        self.assertEqual(p.movimientos, 1)

    def test_nueva_partida_reinicia_tablero(self):
        j = Juego()
        p = j.nueva_partida()
        p.paso((0, 0))
        p2 = j.nueva_partida()
        self.assertTrue(all(
            j.tablero.casilla(f, c) == " " for f in range(3) for c in range(3)
        ))
        self.assertEqual(p2.estado, "en_curso")


if __name__ == "__main__":
    unittest.main()
