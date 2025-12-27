import pygame

class UI:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.font = pygame.font.Font(None, 30)

    def draw(self, screen, player):
        # Display HP
        hp_text = f"HP: {player.hp}"
        hp_surface = self.font.render(hp_text, True, (255, 255, 255))
        screen.blit(hp_surface, (10, 10))

        # Display Inventory
        inventory_text = "Inventory: "
        for item in player.inventory:
            inventory_text += f"[{item.char}] "
        inventory_surface = self.font.render(inventory_text, True, (255, 255, 255))
        screen.blit(inventory_surface, (10, 40))
