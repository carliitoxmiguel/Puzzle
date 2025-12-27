import pygame
import random
from map import Map
from entities import Player, Enemy, Key, Door
from ai import ChaserAI, RandomAI, StationaryAI
from ui import UI

class Game:
    def __init__(self):
        pygame.init()
        self.screen_width = 800
        self.screen_height = 600
        self.tile_size = 40
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Roguelike")
        self.clock = pygame.time.Clock()
        self.is_running = False
        self.map = Map(10, 10, self.tile_size)
        self.ui = UI(self.screen_width, self.screen_height)

        occupied_tiles = set()

        px, py = self.map.find_empty_tile()
        self.player = Player(px, py)
        occupied_tiles.add((px, py))

        kx, ky = self.map.find_empty_tile()
        while (kx, ky) in occupied_tiles:
            kx, ky = self.map.find_empty_tile()
        self.key = Key(kx, ky)
        occupied_tiles.add((kx, ky))

        dx, dy = self.map.find_empty_tile()
        while (dx, dy) in occupied_tiles:
            dx, dy = self.map.find_empty_tile()
        self.door = Door(dx, dy)
        occupied_tiles.add((dx, dy))

        self.entities = [self.player, self.key, self.door]
        for _ in range(3):
            ex, ey = self.map.find_empty_tile()
            while (ex, ey) in occupied_tiles:
                ex, ey = self.map.find_empty_tile()
            occupied_tiles.add((ex, ey))

            enemy_type = random.choice(['goblin', 'orc', 'troll'])
            if enemy_type == 'goblin':
                self.entities.append(Enemy(ex, ey, 'G', (0, 255, 0), hp=30, attack=5, ai=ChaserAI()))
            elif enemy_type == 'orc':
                self.entities.append(Enemy(ex, ey, 'O', (255, 0, 0), hp=50, attack=10, ai=RandomAI()))
            else: # troll
                self.entities.append(Enemy(ex, ey, 'T', (0, 0, 255), hp=80, attack=0, ai=StationaryAI()))


    def run(self):
        self.is_running = True
        try:
            while self.is_running:
                # Player turn
                player_action_taken = False
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.is_running = False
                    elif event.type == pygame.KEYDOWN:
                        if event.key in [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT]:
                            if event.key == pygame.K_UP:
                                self.player.move(0, -1, self.map, self.entities)
                            elif event.key == pygame.K_DOWN:
                                self.player.move(0, 1, self.map, self.entities)
                            elif event.key == pygame.K_LEFT:
                                self.player.move(-1, 0, self.map, self.entities)
                            elif event.key == pygame.K_RIGHT:
                                self.player.move(1, 0, self.map, self.entities)
                            player_action_taken = True

                if not self.is_running:
                    break

                # Enemy turn
                if player_action_taken:
                    for entity in self.entities:
                        if isinstance(entity, Enemy) and entity.hp > 0:
                            entity.update(self.player, self.map, self.entities)

                # Update and draw
                self.update_game_state()
                self.draw_elements()

        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            pygame.quit()

    def update_game_state(self):
        self.entities = [e for e in self.entities if e.hp > 0 or e is self.player or isinstance(e, Door) or isinstance(e, Key)]

        if self.player.hp <= 0:
            print("Game Over!")
            self.is_running = False

        if self.player.x == self.door.x and self.player.y == self.door.y and not any(isinstance(e, Door) for e in self.entities):
            print("You Win!")
            self.is_running = False

    def draw_elements(self):
        self.screen.fill((0, 0, 0))  # Black background
        self.map.draw(self.screen)
        for entity in self.entities:
            entity.draw(self.screen, self.tile_size)
        self.ui.draw(self.screen, self.player)
        pygame.display.flip()
        self.clock.tick(60)

if __name__ == "__main__":
    game = Game()
    game.run()
