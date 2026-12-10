import tkinter as tk
from tkinter import font

from logic import Juego

# --- GUI Class ---

class TicTacToeGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tres en Raya")
        self.window.resizable(False, False)

        self.juego = Juego()
        self.partida = self.juego.nueva_partida()

        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.board_frame = tk.Frame(self.window)
        self.board_frame.pack()

        for row in range(3):
            for col in range(3):
                button = tk.Button(
                    self.board_frame,
                    text="",
                    font=font.Font(size=24, weight="bold"),
                    width=5,
                    height=2,
                    command=lambda r=row, c=col: self.on_button_click(r, c)
                )
                button.grid(row=row, column=col)
                self.buttons[row][col] = button

        self.status_label = tk.Label(
            self.window,
            text="",
            font=font.Font(size=16)
        )
        self.status_label.pack(pady=10)

        self.play_again_button = tk.Button(
            self.window,
            text="Jugar de Nuevo",
            font=font.Font(size=14),
            command=self.reset_game
        )
        self.play_again_button.pack(pady=10)

        self.actualizar_ui()

    def on_button_click(self, row, col):
        if self.partida.estado in ("victoria", "empate"):
            return

        estado = self.partida.paso((row, col))
        if estado == "movimiento_invalido":
            return

        self.actualizar_ui()
        self.procesar_turno_maquina()

    def procesar_turno_maquina(self):
        # Si el jugador actual es la CPU, ejecuta su movimiento.
        # Pensado para cuando se agregue FichaCPU en logic.py.
        if (
            self.partida.jugador_actual.es_maquina
            and self.partida.estado == "en_curso"
        ):
            self.partida.paso()
            self.actualizar_ui()
            self.window.after(300, self.procesar_turno_maquina)

    def actualizar_ui(self):
        # Sincroniza los botones con el estado real del tablero
        for row in range(3):
            for col in range(3):
                valor = self.juego.tablero.casilla(row, col)
                ocupado = valor != " "
                self.buttons[row][col].config(
                    text=valor if ocupado else "",
                    state=tk.DISABLED if ocupado else tk.NORMAL,
                )

        partida = self.partida
        if partida.estado == "victoria":
            self.status_label.config(
                text=f"¡{partida.ganador.nombre} ha ganado!"
            )
            self.desactivar_tablero()
        elif partida.estado == "empate":
            self.status_label.config(text="¡Es un empate!")
            self.desactivar_tablero()
        else:
            self.status_label.config(
                text=f"Turno de {partida.jugador_actual.nombre}"
            )

    def desactivar_tablero(self):
        for row in self.buttons:
            for button in row:
                button.config(state=tk.DISABLED)

    def reset_game(self):
        self.partida = self.juego.nueva_partida()
        self.actualizar_ui()
        self.procesar_turno_maquina()

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    game_gui = TicTacToeGUI()
    game_gui.run()
