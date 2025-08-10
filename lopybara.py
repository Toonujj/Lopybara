
import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Beaver Runner")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
BROWN = (139, 69, 19)
BLACK = (0, 0, 0)

# Load images (you can replace these with your own sprites)
beaver_img = pygame.Surface((50, 50))
beaver_img.fill(BROWN)

twig_img = pygame.Surface((20, 10))
twig_img.fill((160, 82, 45))  # twig color

water_img = pygame.Surface((60, 20))
water_img.fill(BLUE)

# Player class
class Beaver:
    def __init__(self):
        self.image = beaver_img
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 10
        self.speed = 7

    def move(self, dx):
        self.rect.x += dx * self.speed
        # Keep inside screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH

    def draw(self, surface):
        surface.blit(self.image, self.rect)

# Collectible twig
class Twig:
    def __init__(self):
        self.image = twig_img
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -20
        self.speed = 5

    def update(self):
        self.rect.y += self.speed

    def draw(self, surface):
        surface.blit(self.image, self.rect)

# Obstacle water
class Water:
    def __init__(self):
        self.image = water_img
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -20
        self.speed = 6

    def update(self):
        self.rect.y += self.speed

    def draw(self, surface):
        surface.blit(self.image, self.rect)

def main():
    clock = pygame.time.Clock()
    beaver = Beaver()
    twigs = []
    waters = []
    score = 0
    font = pygame.font.SysFont(None, 36)

    twig_spawn_timer = 0
    water_spawn_timer = 0

    running = True
    while running:
        clock.tick(60)
        screen.fill(WHITE)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Get keys
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            beaver.move(-1)
        if keys[pygame.K_RIGHT]:
            beaver.move(1)

        # Spawn twigs
        twig_spawn_timer += 1
        if twig_spawn_timer > 40:
            twigs.append(Twig())
            twig_spawn_timer = 0

        # Spawn water obstacles
        water_spawn_timer += 1
        if water_spawn_timer > 70:
            waters.append(Water())
            water_spawn_timer = 0

        # Update and draw twigs
        for twig in twigs[:]:
            twig.update()
            twig.draw(screen)
            if twig.rect.top > HEIGHT:
                twigs.remove(twig)
            elif twig.rect.colliderect(beaver.rect):
                score += 1
                twigs.remove(twig)

        # Update and draw waters
        for water in waters[:]:
            water.update()
            water.draw(screen)
            if water.rect.top > HEIGHT:
                waters.remove(water)
            elif water.rect.colliderect(beaver.rect):
                # Game over
                running = False

        # Draw player
        beaver.draw(screen)

        # Draw score
        score_text = font.render(f"Twigs Collected: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()

    # Game Over screen
    screen.fill(WHITE)
    game_over_text = font.render("Game Over!", True, BLACK)
    score_text = font.render(f"Final Score: {score}", True, BLACK)
    screen.blit(game_over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 40))
    screen.blit(score_text, (WIDTH // 2 - 100, HEIGHT // 2))
    pygame.display.flip()
    pygame.time.wait(3000)

    pygame.quit()

if __name__ == "__main__":
    main()

