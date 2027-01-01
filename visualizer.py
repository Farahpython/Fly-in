import sys
import pygame

pygame.init()

WIDTH, HEIGHT = 1280, 720
LABELS = ["START", "EXIT"]
YELLOW = (255, 220, 80)
DARK_BLUE = (15, 30, 50)
DARK = (10, 10, 15)
WHITE = (255, 255, 255)
BUTTON_W = 250
BUTTON_H = 56
BUTTON_GAP = 16
BUTTON_CY = 668
BUTTON_X0 = (WIDTH - (len(LABELS)
                      * BUTTON_W + (len(LABELS) - 1) * BUTTON_GAP)) // 2


def button_rect(index: int) -> pygame.Rect:
    x = BUTTON_X0 + index * (BUTTON_W + BUTTON_GAP)
    return pygame.Rect(x, BUTTON_CY - BUTTON_H // 2, BUTTON_W, BUTTON_H)


def draw_menu(screen: pygame.Surface,
              background: pygame.Surface,
              title_font: pygame.font.Font,
              label_font: pygame.font.Font, choice: int) -> None:
    """Draw the main menu and highlight the selected option
    Args:
        screen: the surface on which to draw the menu
        background: the background image of the menu
        title_font: the font used for the menu title
        label_font: the font used for the button labels
        choice: the index of the currently selected button
    """
    screen.blit(background, (0, 0))
    titlet = title_font.render("FLY-IN: ", True, YELLOW)
    screen.blit(titlet, titlet.get_rect(center=(WIDTH // 2, 78)))
    title = title_font.render("DRONE ROUTING", True, YELLOW)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 180)))
    titlem = title_font.render("SYSTEM", True, YELLOW)
    screen.blit(titlem, titlem.get_rect(center=(WIDTH // 2, 282)))
    for i, label in enumerate(LABELS):
        rect = button_rect(i)
        selected = i == choice
        color = YELLOW if selected else DARK_BLUE
        pygame.draw.rect(screen, color, rect, border_radius=12)
        text_color = DARK if selected else WHITE
        text = label_font.render(label, True, text_color)
        screen.blit(text, text.get_rect(center=rect.center))


def run_menu(screen: pygame.Surface, background: pygame.Surface) -> int:
    """Run the main menu and handle user input
    Args:
        screen: The surface on which to display the menu
        background: The background image
    Returns:
        The index of the chosen button in LABELS
    """
    clock = pygame.time.Clock()
    title_font = pygame.font.Font("graphics/font.ttf", 90)
    label_font = pygame.font.Font("graphics/font.ttf", 18)
    choice = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return len(LABELS) - 1

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LEFT, pygame.K_UP,
                                 pygame.K_a, pygame.K_w):
                    choice = (choice - 1) % len(LABELS)
                elif event.key in (pygame.K_RIGHT, pygame.K_DOWN,
                                   pygame.K_d, pygame.K_s):
                    choice = (choice + 1) % len(LABELS)
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return choice
        draw_menu(screen, background, title_font, label_font, choice)
        pygame.display.update()
        clock.tick(60)

def main():
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Fly-in")

        background = pygame.image.load(
            "graphics/BG.png"
        ).convert()
    except (pygame.error, FileNotFoundError) as e:
        print(f"Error: cannot load game assets: {e}")
        pygame.quit()
        sys.exit(1)
    action = run_menu(screen, background)
    if action == 0:
        print("START selected!")
    else:
        print("EXIT selected!")
    pygame.quit()


if __name__ == "__main__":
    main()