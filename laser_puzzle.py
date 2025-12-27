import pygame
import sys

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 40
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
NEON_BLUE = (0, 255, 255)
NEON_GREEN = (57, 255, 20)
NEON_RED = (255, 0, 102)
NEON_YELLOW = (255, 255, 0)
GRAY = (60, 60, 60)

# --- Classes ---

class Game:
    """Main class to manage the game state, logic, and rendering."""
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Laser Puzzle")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.running = True
        self.simulating = False
        self.game_won = False
        self.emitter = Emitter(1, GRID_HEIGHT // 2, (1, 0))
        self.target = Target(GRID_WIDTH - 2, GRID_HEIGHT // 2)
        self.mirrors = []
        self.blocks = [Block(5, 5), Block(10, 8), Block(15, 3)]
        self.laser = None

    def reset_simulation(self):
        """Resets the laser, mirrors, and simulation state."""
        self.simulating = False
        self.game_won = False
        self.laser = None
        self.mirrors = []

    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        pygame.quit()
        sys.exit()

    def handle_events(self):
        """Processes user input and game events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.laser:
                    self.simulating = True
                    start_x = self.emitter.x + self.emitter.direction[0]
                    start_y = self.emitter.y + self.emitter.direction[1]
                    self.laser = Laser(start_x, start_y, self.emitter.direction[0], self.emitter.direction[1])
                if event.key == pygame.K_r:
                    self.reset_simulation()
            if event.type == pygame.MOUSEBUTTONDOWN and not self.simulating:
                mx, my = event.pos
                grid_x, grid_y = mx // GRID_SIZE, my // GRID_SIZE

                existing_mirror = next((m for m in self.mirrors if m.x == grid_x and m.y == grid_y), None)

                if existing_mirror:
                    if event.button == 1:  # Left click to change angle
                        existing_mirror.angle = 135 if existing_mirror.angle == 45 else 45
                    elif event.button == 3:  # Right click to remove
                        self.mirrors.remove(existing_mirror)
                elif event.button == 1:  # Left click on empty cell to place
                    # Check if the cell is occupied by another object
                    is_occupied = (grid_x == self.emitter.x and grid_y == self.emitter.y) or \
                                  (grid_x == self.target.x and grid_y == self.target.y) or \
                                  any(b.x == grid_x and b.y == grid_y for b in self.blocks)

                    if not is_occupied:
                        self.mirrors.append(Mirror(grid_x, grid_y, 135))

    def update(self):
        """Updates the game state."""
        if not self.simulating or not self.laser:
            return

        self.laser.move()
        lx, ly = self.laser.x, self.laser.y

        # Check for win condition
        if lx == self.target.x and ly == self.target.y:
            self.simulating = False
            self.game_won = True
            return

        # Check for out of bounds
        if not (0 <= lx < GRID_WIDTH and 0 <= ly < GRID_HEIGHT):
            self.simulating = False
            self.laser = None
            return

        # Check for collision with mirrors
        for mirror in self.mirrors:
            if lx == mirror.x and ly == mirror.y:
                if mirror.angle == 45: # '/'
                    self.laser.dx, self.laser.dy = -self.laser.dy, -self.laser.dx
                else: # '\'
                    self.laser.dx, self.laser.dy = self.laser.dy, self.laser.dx
                return

        # Check for collision with blocks
        for block in self.blocks:
            if lx == block.x and ly == block.y:
                self.simulating = False
                self.laser = None
                return

    def draw_grid(self):
        """Draws the grid lines on the screen."""
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, GRAY, (0, y), (SCREEN_WIDTH, y))

    def draw_ui(self):
        """Draws UI elements like instructions and win messages."""
        if self.game_won:
            win_text = self.font.render("YOU WIN!", True, NEON_GREEN)
            text_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(win_text, text_rect)
        else:
            instructions1 = "L-Click: Place/Rotate | R-Click: Remove"
            instructions2 = "Space: Fire Laser | R: Reset Board"
            inst_text1 = self.font.render(instructions1, True, WHITE)
            inst_text2 = self.font.render(instructions2, True, WHITE)
            self.screen.blit(inst_text1, (10, 10))
            self.screen.blit(inst_text2, (10, 40))


    def draw(self):
        """Renders the game objects to the screen."""
        self.screen.fill(BLACK)
        self.draw_grid()

        self.emitter.draw(self.screen)
        self.target.draw(self.screen)

        for mirror in self.mirrors:
            mirror.draw(self.screen)

        for block in self.blocks:
            block.draw(self.screen)

        if self.laser:
            self.laser.draw(self.screen)

        self.draw_ui()

        pygame.display.flip()


class Laser:
    """Represents the laser beam."""
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.path = [(x, y)]

    def move(self):
        """Moves the laser one step in its current direction."""
        self.x += self.dx
        self.y += self.dy
        self.path.append((self.x, self.y))

    def draw(self, screen):
        """Draws the laser path."""
        if len(self.path) > 1:
            pygame.draw.lines(screen, NEON_RED, False, [(px * GRID_SIZE + GRID_SIZE // 2, py * GRID_SIZE + GRID_SIZE // 2) for px, py in self.path], 2)


class Emitter:
    """The starting point of the laser."""
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.direction = direction # (dx, dy)

    def draw(self, screen):
        """Draws the emitter on the grid."""
        rect = pygame.Rect(self.x * GRID_SIZE, self.y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, NEON_BLUE, rect, 3)


class Target:
    """The goal for the laser to hit."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def draw(self, screen):
        """Draws the target on the grid."""
        center = (self.x * GRID_SIZE + GRID_SIZE // 2, self.y * GRID_SIZE + GRID_SIZE // 2)
        pygame.draw.circle(screen, NEON_GREEN, center, GRID_SIZE // 2 - 5)


class Mirror:
    """Reflects the laser."""
    def __init__(self, x, y, angle=45):
        self.x = x
        self.y = y
        self.angle = angle  # 45 or 135 degrees

    def draw(self, screen):
        """Draws the mirror on the grid."""
        if self.angle == 45:
            start_pos = (self.x * GRID_SIZE, self.y * GRID_SIZE + GRID_SIZE)
            end_pos = (self.x * GRID_SIZE + GRID_SIZE, self.y * GRID_SIZE)
        else: # 135
            start_pos = (self.x * GRID_SIZE, self.y * GRID_SIZE)
            end_pos = (self.x * GRID_SIZE + GRID_SIZE, self.y * GRID_SIZE + GRID_SIZE)
        pygame.draw.line(screen, NEON_YELLOW, start_pos, end_pos, 4)

class Block:
    """Absorbs the laser."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def draw(self, screen):
        """Draws the block on the grid."""
        rect = pygame.Rect(self.x * GRID_SIZE, self.y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, GRAY, rect)

if __name__ == "__main__":
    game = Game()
    game.run()
