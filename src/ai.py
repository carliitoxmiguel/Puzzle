import random

class ChaserAI:
    def update(self, enemy, player, game_map, entities):
        dx = player.x - enemy.x
        dy = player.y - enemy.y

        if abs(dx) > abs(dy):
            enemy.move(dx // abs(dx) if dx != 0 else 0, 0, game_map, entities)
        else:
            enemy.move(0, dy // abs(dy) if dy != 0 else 0, game_map, entities)

class RandomAI:
    def update(self, enemy, player, game_map, entities):
        dx, dy = random.choice([(0, -1), (0, 1), (-1, 0), (1, 0)])
        enemy.move(dx, dy, game_map, entities)

class StationaryAI:
    def update(self, enemy, player, game_map, entities):
        pass
