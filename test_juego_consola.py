# -*- coding: utf-8 -*-
"""
Tests for Juego de Consola de Puzzle y Estrategia
"""

import unittest
from unittest.mock import patch
from juego_consola import Jugador, Enemigo, Tablero, Juego

class TestJuego(unittest.TestCase):
    """Test suite for the console game."""

    def test_jugador_movimiento(self):
        """Test player movement and energy consumption."""
        jugador = Jugador(5, 5, energia=10)
        jugador.mover(1, 0)
        self.assertEqual((jugador.x, jugador.y), (6, 5))
        self.assertEqual(jugador.energia, 9)

    def test_jugador_sin_energia(self):
        """Test player has no energy."""
        jugador = Jugador(1, 1, energia=1)
        jugador.mover(0, 1)
        self.assertFalse(jugador.tiene_energia())

    def test_enemigo_movimiento(self):
        """Test enemy movement and direction change."""
        enemigo = Enemigo(1, 1, direccion=1)
        # Test initial movement
        enemigo.mover(10)
        self.assertEqual(enemigo.x, 2)

        # Test boundary collision and direction change
        enemigo.x = 8  # Move enemy close to the right boundary (ancho - 2)
        enemigo.mover(10) # ancho = 10
        self.assertEqual(enemigo.x, 9) # Moves to the boundary
        self.assertEqual(enemigo.direccion, -1) # Changes direction

        # Test movement after direction change
        enemigo.mover(10)
        self.assertEqual(enemigo.x, 8) # Moves back

    def test_tablero_generacion(self):
        """Test that the board is generated with all elements."""
        tablero = Tablero(20, 10, num_enemigos=3)
        self.assertIsInstance(tablero.jugador, Jugador)
        # The number of enemies can be less if random positions overlap
        self.assertLessEqual(len(tablero.enemigos), 3)
        # Simple check to see if at least one obstacle was placed
        self.assertTrue(any(
            '#' in fila for fila in tablero.grid
        ))

    def test_movimiento_valido(self):
        """Test the move validation logic."""
        tablero = Tablero(10, 10, num_obstaculos=0)
        tablero.grid[5][6] = '#' # Place an obstacle
        self.assertTrue(tablero.es_movimiento_valido(5, 5))
        self.assertFalse(tablero.es_movimiento_valido(6, 5))
        self.assertFalse(tablero.es_movimiento_valido(10, 10))

    def test_victoria(self):
        """Test the win condition."""
        juego = Juego(ancho=10, alto=10)
        # Move player to the exit
        juego.tablero.jugador.x = juego.tablero.salida_x
        juego.tablero.jugador.y = juego.tablero.salida_y

        juego._actualizar_juego() # This should trigger the win condition

        self.assertTrue(juego.terminado)
        self.assertEqual(juego.mensaje_final, "¡Felicidades! ¡Llegaste a la salida!")

    def test_derrota_por_colision(self):
        """Test the game-over condition on enemy collision."""
        juego = Juego(ancho=10, alto=10)
        # Manually place player and enemy adjacent, with enemy moving towards player
        juego.tablero.jugador.x = 5
        juego.tablero.jugador.y = 5
        enemigo = juego.tablero.enemigos[0]
        enemigo.x = 4
        enemigo.y = 5
        enemigo.direccion = 1 # Ensure it moves right, towards the player

        juego._actualizar_juego() # Enemy will move into the player's square

        self.assertTrue(juego.terminado)
        self.assertIn("atrapado por un enemigo", juego.mensaje_final)

    def test_derrota_sin_energia(self):
        """Test the game-over condition on running out of energy."""
        juego = Juego(ancho=10, alto=10)
        juego.tablero.jugador.energia = 0 # Set energy to 0

        juego._comprobar_fin_juego() # Check for game over

        self.assertTrue(juego.terminado)
        self.assertIn("sin energía", juego.mensaje_final)

if __name__ == '__main__':
    unittest.main()
