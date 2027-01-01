import pygame

from constants import GREEN, WHITE, HEIGHT, WIDTH

def draw_centered_text(screen: pygame.Surface, text: str, size: int,
                       center_y: int, color: tuple = WHITE,
                       x: int = None) -> None:
    """Draw text centered horizontally on the screen."""
    font = pygame.font.Font("graphics/font.ttf", size)
    surface = font.render(text, True, color)
    if x is None:
        x = screen.get_width() // 2
    rect = surface.get_rect(center=(x, center_y))
    screen.blit(surface, rect)


def choose_difficulty(screen: pygame.Surface) -> str:
    """Run the difficulty selection menu, letting the player
        choose a difficulty level.

       Args:
       screen: the surface to draw the difficulty selection menu on.

      Returns:
      The selected option as a string: "Easy", "Medium", "Hard".
"""
    options = ["Easy", "Medium", "Hard"]
    selected = 0
    clock = pygame.time.Clock()
    background = pygame.image.load("graphics/difficulty_selection.png").convert()
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
    background.set_alpha(150)
    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w):
                    selected = (selected - 1) % len(options)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    selected = (selected + 1) % len(options)
                elif event.key == pygame.K_RETURN:
                    return options[selected]
        screen.fill((0, 0, 0))
        screen.blit(background, (0, 0))
        draw_centered_text(screen, "SELECT YOUR DIFFICULTY", 50, 170, WHITE)
        for i, option in enumerate(options):
            color = GREEN if i == selected else WHITE
            draw_centered_text(screen, option, 40, 400, color, x=300 + i * 400)
        pygame.display.update()