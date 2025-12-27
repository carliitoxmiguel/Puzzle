# -*- coding: utf-8 -*-
"""
Juego de Consola de Puzzle y Estrategia

Este script implementa un juego de consola donde el jugador ('P') debe
navegar por una cuadrícula para llegar a la salida ('E'), evitando
obstáculos ('#') y enemigos ('X'). El jugador tiene una cantidad
limitada de energía, que se consume con cada movimiento. Los enemigos
se mueven en patrones predecibles, añadiendo un elemento de estrategia.
"""

import os
import random

# --- Constantes del Juego ---

# Marcadores del tablero para cada elemento del juego.
JUGADOR = 'P'
SALIDA = 'E'
OBSTACULO = '#'
ENEMIGO = 'X'
VACIO = '.'

# Teclas de control para el movimiento del jugador.
ARRIBA = 'w'
ABAJO = 's'
IZQUIERDA = 'a'
DERECHA = 'd'

# --- Clases del Juego ---

class Personaje:
    """
    Clase base para cualquier personaje en el juego (jugador o enemigo).

    Atributos:
        x (int): La coordenada X del personaje en la cuadrícula.
        y (int): La coordenada Y del personaje en la cuadrícula.
    """

    def __init__(self, x, y):
        """Inicializa un personaje con su posición (x, y)."""
        self.x = x
        self.y = y


class Jugador(Personaje):
    """
    Clase que representa al jugador.

    Hereda de Personaje y añade la gestión de la energía.
    """

    def __init__(self, x, y, energia=20):
        """
        Inicializa al jugador con una posición y una cantidad de energía.

        Args:
            energia (int): La energía inicial del jugador.
        """
        super().__init__(x, y)
        self.energia = energia

    def mover(self, dx, dy):
        """
        Mueve al jugador una distancia (dx, dy) y reduce su energía.

        Args:
            dx (int): El cambio en la coordenada X.
            dy (int): El cambio en la coordenada Y.
        """
        self.x += dx
        self.y += dy
        self.energia -= 1

    def tiene_energia(self):
        """Comprueba si al jugador le queda energía."""
        return self.energia > 0


class Enemigo(Personaje):
    """
    Clase que representa a un enemigo.

    Hereda de Personaje y añade un patrón de movimiento simple.
    """

    def __init__(self, x, y, direccion=1):
        """
        Inicializa un enemigo con posición y dirección de movimiento.

        Args:
            direccion (int): La dirección inicial del movimiento (1 o -1).
        """
        super().__init__(x, y)
        self.direccion = direccion  # 1 para derecha, -1 para izquierda

    def mover(self, ancho):
        """
        Mueve al enemigo horizontalmente. Invierte la dirección al chocar
        con los límites del tablero.

        Args:
            ancho (int): El ancho del tablero para detectar los bordes.
        """
        self.x += self.direccion
        if self.x <= 0 or self.x >= ancho - 1:
            self.direccion *= -1


class Tablero:
    """
    Clase que representa el tablero de juego.

    Gestiona la cuadrícula, los elementos del juego y la visualización.
    """

    def __init__(self, ancho, alto, num_obstaculos=10, num_enemigos=3):
        """
        Inicializa el tablero, generando un nuevo nivel.

        Args:
            ancho (int): El ancho del tablero.
            alto (int): El alto del tablero.
            num_obstaculos (int): El número de obstáculos a generar.
            num_enemigos (int): El número de enemigos a generar.
        """
        self.ancho = ancho
        self.alto = alto
        self.grid = [[VACIO for _ in range(ancho)] for _ in range(alto)]
        self._generar_nivel(num_obstaculos, num_enemigos)

    def _generar_nivel(self, num_obstaculos, num_enemigos):
        """
        Genera un nivel aleatorio, colocando al jugador, la salida,
        obstáculos y enemigos en posiciones aleatorias.
        """
        # Colocar jugador y salida en posiciones fijas
        self.jugador = Jugador(1, 1)
        self.grid[1][1] = JUGADOR

        self.salida_x = self.ancho - 2
        self.salida_y = self.alto - 2
        self.grid[self.salida_y][self.salida_x] = SALIDA

        # Colocar obstáculos aleatoriamente
        for _ in range(num_obstaculos):
            x, y = self._posicion_aleatoria()
            if self.grid[y][x] == VACIO and (x, y) != (self.salida_x, self.salida_y):
                self.grid[y][x] = OBSTACULO

        # Colocar enemigos aleatoriamente
        self.enemigos = []
        for _ in range(num_enemigos):
            x, y = self._posicion_aleatoria()
            if self.grid[y][x] == VACIO and (x, y) != (self.salida_x, self.salida_y):
                enemigo = Enemigo(x, y)
                self.enemigos.append(enemigo)
                self.grid[y][x] = ENEMIGO

    def _posicion_aleatoria(self):
        """Devuelve una tupla (x, y) con una posición aleatoria en el tablero."""
        return random.randint(1, self.ancho - 2), random.randint(1, self.alto - 2)

    def dibujar(self):
        """Limpia la consola y dibuja el estado actual del tablero."""
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"Energía: {self.jugador.energia}")
        for fila in self.grid:
            print(" ".join(fila))
        print("\nMovimientos: w (arriba), s (abajo), a (izquierda), d (derecha), q (salir)")

    def es_movimiento_valido(self, x, y):
        """
        Comprueba si una posición (x, y) es válida para moverse.

        Un movimiento es válido si está dentro de los límites del tablero y
        no es un obstáculo.
        """
        return 0 <= y < self.alto and 0 <= x < self.ancho and self.grid[y][x] != OBSTACULO

    def actualizar_movimientos(self):
        """
        Actualiza la cuadrícula para reflejar las nuevas posiciones del
        jugador y los enemigos después de un movimiento.
        """
        # Limpiar las posiciones anteriores de los personajes
        for y in range(self.alto):
            for x in range(self.ancho):
                if self.grid[y][x] in [JUGADOR, ENEMIGO]:
                    self.grid[y][x] = VACIO

        # Dibujar las nuevas posiciones
        self.grid[self.jugador.y][self.jugador.x] = JUGADOR
        for enemigo in self.enemigos:
            self.grid[enemigo.y][enemigo.x] = ENEMIGO

class Juego:
    """
    Clase principal que orquesta el juego.

    Gestiona el bucle principal, la entrada del jugador y las condiciones de fin de juego.
    """

    def __init__(self, ancho=20, alto=10):
        """Inicializa el juego, creando un nuevo tablero."""
        self.tablero = Tablero(ancho, alto)
        self.terminado = False
        self.mensaje_final = ""

    def iniciar(self):
        """Inicia y gestiona el bucle principal del juego."""
        while not self.terminado:
            self.tablero.dibujar()
            self._procesar_input()
            if not self.terminado:
                self._actualizar_juego()
                self._comprobar_fin_juego()

        print(self.mensaje_final)

    def _procesar_input(self):
        """
        Procesa la entrada del teclado del jugador para realizar movimientos.
        """
        movimiento = input("Mueve con w/a/s/d (q para salir): ").lower()
        if movimiento == 'q':
            self.terminado = True
            self.mensaje_final = "¡Saliste del juego!"
            return

        # Mapeo de teclas a cambios de coordenadas (dx, dy)
        dx, dy = 0, 0
        if movimiento == ARRIBA: dy = -1
        elif movimiento == ABAJO: dy = 1
        elif movimiento == IZQUIERDA: dx = -1
        elif movimiento == DERECHA: dx = 1

        # Mover al jugador si el movimiento es válido
        px, py = self.tablero.jugador.x, self.tablero.jugador.y
        if self.tablero.es_movimiento_valido(px + dx, py + dy):
            self.tablero.jugador.mover(dx, dy)

    def _actualizar_juego(self):
        """
        Actualiza el estado del juego, moviendo a los enemigos y
        refrescando el tablero.
        """
        # Comprobar victoria antes de mover enemigos
        if self._comprobar_victoria():
            return

        for enemigo in self.tablero.enemigos:
            enemigo.mover(self.tablero.ancho)

        # Comprobar colisión después de mover enemigos
        if self._comprobar_colision():
            return

        self.tablero.actualizar_movimientos()

    def _comprobar_victoria(self):
        """Comprueba si el jugador ha llegado a la salida."""
        jugador = self.tablero.jugador
        if jugador.x == self.tablero.salida_x and jugador.y == self.tablero.salida_y:
            self.terminado = True
            self.mensaje_final = "¡Felicidades! ¡Llegaste a la salida!"
            return True
        return False

    def _comprobar_colision(self):
        """Comprueba si el jugador ha chocado con un enemigo."""
        jugador = self.tablero.jugador
        for enemigo in self.tablero.enemigos:
            if jugador.x == enemigo.x and jugador.y == enemigo.y:
                self.terminado = True
                self.mensaje_final = "¡Has sido atrapado por un enemigo! Fin del juego."
                return True
        return False

    def _comprobar_fin_juego(self):
        """
        Comprueba las condiciones de fin de juego (victoria o derrota).
        """
        # La victoria y la colisión se comprueban en _actualizar_juego
        # para un flujo más lógico.

        jugador = self.tablero.jugador

        # Derrota por quedarse sin energía
        if not jugador.tiene_energia():
            self.terminado = True
            self.mensaje_final = "¡Te quedaste sin energía! Fin del juego."
            return

# --- Punto de Entrada Principal ---

if __name__ == "__main__":
    # Crea una instancia del juego y lo inicia.
    juego = Juego()
    juego.iniciar()
