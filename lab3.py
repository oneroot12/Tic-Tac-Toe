# Gato
import sys
import random

winning_combs = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [
    0, 3, 6], [1, 4, 7], [2, 5, 8], [6, 4, 2], [8, 4, 0]]


class Jugador:
    def seleccionar_mov(self):
        movimiento = random.randint(0, 8)
        return movimiento


class Game:
    def __init__(self, turno):
        self.tablero = {0: " ", 1: " ", 2: " ", 3: " ",
                        4: " ", 5: " ", 6: " ", 7: " ", 8: " "}
        self.turno = turno

    def poner_ficha(self, movimiento):
        self.tablero[movimiento] = self.turno

    def cambiar_turno(self):
        if self.turno == "X":
            self.turno = "O"
        elif self.turno == "O":
            self.turno = "X"

    def movimientos(self, movimiento):
        move = movimiento.seleccionar_mov()
        if move in self.tablero:
            if self.tablero[move] == " ":
                self.poner_ficha(move)
                return True
            else:
                return False
        else:
            return False

    def clear_tablero(self):
        for i in self.tablero:
            self.tablero[i] = " "

    def check_win(self):
        for a, b, c in winning_combs:
            if self.tablero[a] == self.tablero[b] == self.tablero[c] and self.tablero[a] != " ":
                winner = self.tablero[a]
                return winner

    def check_tie(self):
        if " " not in self.tablero.values():
            tie = "T"
            return tie

    def imprimir_tablero(self):
        print(f"{self.tablero[0]} | {self.tablero[1]} | {self.tablero[2]}")
        print(f"--+---+--")
        print(f"{self.tablero[3]} | {self.tablero[4]} | {self.tablero[5]}")
        print(f"--+---+--")
        print(f"{self.tablero[6]} | {self.tablero[7]} | {self.tablero[8]}")


game = Game("X")
jugador = Jugador()
movimiento = jugador.seleccionar_mov()
results = []
print(game.tablero, game.turno)

for i in range(1000):
    game = Game("X")
    while True:
        if game.movimientos(movimiento) == True:
            game.cambiar_turno()
        game.imprimir_tablero()
        print("-")
        game.check_win()
        winner = game.check_win()
        if winner != None:
            print(f"{winner} ganó.")
            results.append(winner)
            game.clear_tablero()
            break
        tie = game.check_tie()
        if tie == "T":
            results.append("T")
            game.clear_tablero()
            break


def resultados():
    print(f"X ganó {results.count("X")} veces.")
    print(f"O ganó {results.count("O")} veces.")
    print(f"Empataron {results.count("T")} veces.")


resultados()
