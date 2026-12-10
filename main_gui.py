import tkinter as tk
from tkinter import font

from logic import Ficha, FichaCPU, Juego


class TicTacToeGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tres en Raya")
        self.window.resizable(False, False)

        self.juego = None
        self.partida = None

        self._crear_setup()
        self._crear_tablero()

    # --- Setup (selección de modo) ---

    def _crear_setup(self):
        self.setup_frame = tk.Frame(self.window)
        self.setup_frame.pack(padx=20, pady=20)

        tk.Label(
            self.setup_frame,
            text="Tres en Raya",
            font=font.Font(size=20, weight="bold"),
        ).pack(pady=(0, 15))

        tk.Label(self.setup_frame, text="Modo de juego:").pack(anchor="w")
        self.modo_var = tk.StringVar(value="cpu")
        for texto, valor in (("Dos jugadores", "2p"), ("Contra CPU", "cpu")):
            tk.Radiobutton(
                self.setup_frame,
                text=texto,
                variable=self.modo_var,
                value=valor,
                font=font.Font(size=12),
            ).pack(anchor="w")

        tk.Label(self.setup_frame, text="Dificultad CPU:", pady=(10, 0)).pack(anchor="w")
        self.dificultad_var = tk.StringVar(value="dificil")
        for texto, valor in (("Fácil", "facil"), ("Difícil", "dificil")):
            tk.Radiobutton(
                self.setup_frame,
                text=texto,
                variable=self.dificultad_var,
                value=valor,
                font=font.Font(size=12),
            ).pack(anchor="w")

        tk.Button(
            self.setup_frame,
            text="Comenzar",
            font=font.Font(size=14, weight="bold"),
            command=self.iniciar_juego,
        ).pack(pady=15)

    # --- Tablero de juego ---

    def _crear_tablero(self):
        self.game_frame = tk.Frame(self.window)

        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        board_frame = tk.Frame(self.game_frame)
        board_frame.pack()

        for row in range(3):
            for col in range(3):
                button = tk.Button(
                    board_frame,
                    text="",
                    font=font.Font(size=24, weight="bold"),
                    width=5,
                    height=2,
                    command=lambda r=row, c=col: self.on_button_click(r, c),
                )
                button.grid(row=row, column=col)
                self.buttons[row][col] = button

        self.status_label = tk.Label(
            self.game_frame,
            text="",
            font=font.Font(size=16),
        )
        self.status_label.pack(pady=10)

        botones_frame = tk.Frame(self.game_frame)
        botones_frame.pack(pady=10)

        tk.Button(
            botones_frame,
            text="Jugar de Nuevo",
            font=font.Font(size=14),
            command=self.reset_game,
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            botones_frame,
            text="Menú",
            font=font.Font(size=14),
            command=self.volver_al_menu,
        ).pack(side=tk.LEFT, padx=5)

    def iniciar_juego(self):
        if self.modo_var.get() == "cpu":
            self.juego = Juego(Ficha("X"), FichaCPU("O", "CPU", self.dificultad_var.get()))
        else:
            self.juego = Juego(Ficha("X"), Ficha("O"))
        self.partida = self.juego.nueva_partida()

        self.setup_frame.pack_forget()
        self.game_frame.pack(padx=20, pady=20)
        self.actualizar_ui()
        self.procesar_turno_maquina()

    # --- Lógica de juego ---

    def on_button_click(self, row, col):
        if (
            self.partida is None
            or self.partida.estado in ("victoria", "empate")
            or self.partida.jugador_actual.es_maquina
        ):
            return

        estado = self.partida.paso((row, col))
        if estado == "movimiento_invalido":
            return

        self.actualizar_ui()
        self.procesar_turno_maquina()

    def procesar_turno_maquina(self):
        # Si el jugador actual es la CPU, ejecuta su movimiento.
        if (
            self.partida is not None
            and self.partida.jugador_actual.es_maquina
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

    def volver_al_menu(self):
        self.game_frame.pack_forget()
        self.setup_frame.pack(padx=20, pady=20)

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    game_gui = TicTacToeGUI()
    game_gui.run()
