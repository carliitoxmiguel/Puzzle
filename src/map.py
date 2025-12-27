import random
import pygame

class Map:
    def __init__(self, width, height, tile_size):
        self.width = width
        self.height = height
        self.tile_size = tile_size
        self.tiles = self._generate_map()

    def _generate_map(self):
        # Create a 2D list filled with floor tiles initially
        tiles = [['.' for _ in range(self.width)] for _ in range(self.height)]

        # Create a border of walls
        for y in range(self.height):
            for x in range(self.width):
                if x == 0 or x == self.width - 1 or y == 0 or y == self.height - 1:
                    tiles[y][x] = '#'
                else:
                    # Add some random walls internally
                    if random.random() < 0.2: # 20% chance of a wall
                        tiles[y][x] = '#'
        return tiles

    def draw(self, screen):
        for y in range(self.height):
            for x in range(self.width):
                rect = pygame.Rect(x * self.tile_size, y * self.tile_size, self.tile_size, self.tile_size)
                if self.tiles[y][x] == '#':
                    pygame.draw.rect(screen, (100, 100, 100), rect)  # Gray for walls
                else:
                    pygame.draw.rect(screen, (50, 50, 50), rect)    # Dark gray for floor

    def find_empty_tile(self):
        while True:
            x = random.randint(1, self.width - 2)
            y = random.randint(1, self.height - 2)
            if self.tiles[y][x] == '.':
                return x, y
