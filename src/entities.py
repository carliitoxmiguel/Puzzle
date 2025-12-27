import pygame
from ai import ChaserAI, RandomAI, StationaryAI

class Entity:
    def __init__(self, x, y, char, color, hp=0, attack=0):
        self.x = x
        self.y = y
        self.char = char
        self.color = color
        self.hp = hp
        self.attack = attack

    def draw(self, screen, tile_size):
        font = pygame.font.Font(None, tile_size)
        text = font.render(self.char, True, self.color)
        screen.blit(text, (self.x * tile_size, self.y * tile_size))

    def move(self, dx, dy, game_map, entities):
        new_x = self.x + dx
        new_y = self.y + dy

        target = None
        for entity in entities:
            if entity.x == new_x and entity.y == new_y:
                target = entity
                break

        if game_map.tiles[new_y][new_x] != '#' and not target:
            self.x = new_x
            self.y = new_y

        if target:
            self.handle_collision(target)

    def handle_collision(self, target):
        if isinstance(self, Enemy) and isinstance(target, Player):
            self.attack_entity(target)

    def attack_entity(self, target):
        damage = self.attack
        target.hp -= damage
        print(f"{self.char} attacks {target.char} for {damage} damage!")
        if target.hp <= 0:
            print(f"{target.char} has been defeated!")


class Player(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, '@', (255, 255, 255), hp=100, attack=10)
        self.inventory = []

    def move(self, dx, dy, game_map, entities):
        new_x = self.x + dx
        new_y = self.y + dy

        target = None
        for entity in entities:
            if entity.x == new_x and entity.y == new_y:
                target = entity
                break

        if game_map.tiles[new_y][new_x] != '#' and not target:
            self.x = new_x
            self.y = new_y

        if target:
            if isinstance(target, Enemy):
                self.attack_entity(target)
            elif isinstance(target, Key):
                self.pickup_key(target, entities)
            elif isinstance(target, Door):
                self.open_door(target, entities)

    def pickup_key(self, key, entities):
        self.inventory.append(key)
        entities.remove(key)
        print("You picked up a key!")

    def open_door(self, door, entities):
        if any(isinstance(item, Key) for item in self.inventory):
            print("You unlocked the door!")
            entities.remove(door)
        else:
            print("The door is locked!")

class Enemy(Entity):
    def __init__(self, x, y, char, color, hp, attack, ai):
        super().__init__(x, y, char, color, hp, attack)
        self.ai = ai

    def update(self, player, game_map, entities):
        self.ai.update(self, player, game_map, entities)

class Key(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, 'K', (255, 255, 0))

class Door(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, 'D', (255, 165, 0))
