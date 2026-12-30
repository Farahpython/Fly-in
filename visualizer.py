import sys
import pygame

pygame.init()

WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720

try:
    display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Fly-in')
    background = pygame.image.load("graphics/BG.png").convert()

except (pygame.error, FileNotFoundError) as e:
        print(f"Error: cannot load game assets: {e}")
        pygame.quit()
        sys.exit(1)
        
while True:
        action = menu.run_menu(screen, background)
        if action == 0:
            if game_screen.run_game(screen, config) == "quit":
                break
        elif action == 1:
            if game_screen.highscore_menu(
                    screen, config["highscore_filename"]) == "quit":
                break
        elif action == 2:
            menu.run_instructions(screen, background)
        else:
            break

while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        display_surface.blit(background, (0, 0))
        pygame.display.update()
pygame.quit()