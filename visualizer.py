
import sys
import cv2
import pygame
from map_selection import choose_difficulty
from ui_helpers import update_typing_animation
from constants import GREEN, WHITE, HEIGHT, WIDTH, TYPING_SPEED, CURSOR_SPEED
pygame.init()
LABELS = ["START", "ABOUT", "EXIT"]
TITLES = ["FLY-IN: A", "DRONE ROUTING", "SYSTEM"]
TITLE_POSITIONS = [98, 200, 302]
GREEN = (80, 200, 120)
DARK = (10, 10, 15)
BUTTON_W = 280
BUTTON_H = 70
BUTTON_GAP = 140
BUTTON_CY = 620
BUTTON_X0 = (
    WIDTH - (
        len(LABELS) * BUTTON_W
        + (len(LABELS) - 1) * BUTTON_GAP
    )
) // 2
ABOUT = [
        "FLY-IN is a drone-routing simulation.",
        "Drones navigate through interconnected hubs.",
        "Each connection has a limited capacity.",
        "Movement costs depend on hub zones.",
        "The objective is to reach the destination",
        "while respecting all movement constraints."
        ]


def button_rect(index: int) -> pygame.Rect:
    x = BUTTON_X0 + index * (BUTTON_W + BUTTON_GAP)

    return pygame.Rect(
        x,
        BUTTON_CY - BUTTON_H // 2,
        BUTTON_W,
        BUTTON_H
    )


def draw_menu(
    screen,
    background,
    title_font,
    label_font,
    choice,
    current_line,
    char_index,
    cursor_visible
):
    screen.blit(background, (0, 0))
    overlay = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )
    overlay.fill((0, 0, 0, 110))
    screen.blit(overlay, (0, 0))
    for i, (line, y) in enumerate(
        zip(TITLES, TITLE_POSITIONS)
    ):
        if i < current_line:
            visible_text = line
        elif i == current_line:
            visible_text = line[:char_index]
            if cursor_visible:
                visible_text += "_"
        else:
            visible_text = ""
        text = title_font.render(
            visible_text,
            True,
            WHITE
        )
        screen.blit(
            text,
            text.get_rect(
                center=(WIDTH // 2, y)
            )
        )
    for i, label in enumerate(LABELS):
        rect = button_rect(i)
        selected = i == choice
        color = WHITE if selected else GREEN
        pygame.draw.rect(
            screen,
            color,
            rect,
            border_radius=12
        )
        text_color = DARK if selected else WHITE
        text = label_font.render(
            label,
            True,
            text_color
        )
        screen.blit(
            text,
            text.get_rect(center=rect.center)
        )



def run_menu(screen, video):
    clock = pygame.time.Clock()

    pygame.mixer.music.load("sounds/hover.wav")
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play()

    title_font = pygame.font.Font(
        "graphics/font.ttf", 75
    )
    label_font = pygame.font.Font(
        "graphics/font.ttf", 28
    )

    choice = 0
    current_line = 0
    char_index = 0
    animation_state = "typing"
    cursor_visible = True

    last_update = pygame.time.get_ticks()
    last_cursor_update = pygame.time.get_ticks()

    video_fps = video.get(cv2.CAP_PROP_FPS)
    if video_fps <= 0:
        video_fps = 30

    frame_delay = 1000 / video_fps
    last_video_update = -frame_delay
    background = None

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 1

            if event.type == pygame.KEYDOWN:
                if event.key in (
                    pygame.K_LEFT,
                    pygame.K_UP,
                    pygame.K_a,
                    pygame.K_w
                ):
                    choice = (
                        choice - 1
                    ) % len(LABELS)

                elif event.key in (
                    pygame.K_RIGHT,
                    pygame.K_DOWN,
                    pygame.K_d,
                    pygame.K_s
                ):
                    choice = (
                        choice + 1
                    ) % len(LABELS)

                elif event.key in (
                    pygame.K_RETURN,
                    pygame.K_SPACE
                ):
                    return choice

        current_time = pygame.time.get_ticks()

        # Update battlefield video
        if current_time - last_video_update >= frame_delay:

            success, frame = video.read()

            if not success:
                video.set(
                    cv2.CAP_PROP_POS_FRAMES,
                    0
                )
                success, frame = video.read()

            if success:
                frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                background = pygame.image.frombuffer(
                    frame.tobytes(),
                    (frame.shape[1], frame.shape[0]),
                    "RGB"
                ).copy()

                background = pygame.transform.scale(
                    background,
                    (WIDTH, HEIGHT)
                )
            last_video_update = current_time
        (
            current_line,
            char_index,
            animation_state,
            cursor_visible,
            last_update,
            last_cursor_update
        ) = update_typing_animation(
            current_time,
            TITLES,
            current_line,
            char_index,
            animation_state,
            cursor_visible,
            last_update,
            last_cursor_update,
            TYPING_SPEED,
            CURSOR_SPEED
        )
        if background is not None:
            draw_menu(
                screen,
                background,
                title_font,
                label_font,
                choice,
                current_line,
                char_index,
                cursor_visible
            )
        pygame.display.update()
        clock.tick(60)


def run_about(screen: pygame.Surface,
                     background: pygame.Surface) -> None:
    """Display the instructions screen and handle user input
    Args:
        screen: The surface to draw
        background: The background image
    """
    clock = pygame.time.Clock()
    title_font = pygame.font.Font("graphics/font.ttf", 50)
    line_font = pygame.font.Font("graphics/font.ttf", 20)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN,
                                 pygame.K_ESCAPE, pygame.K_SPACE):
                    return
        screen.blit(background, (0, 0))
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))
        screen.blit(overlay, (0, 0))
        panel = pygame.Rect(180, 160, 920, 500)
        pygame.draw.rect(
            screen, WHITE, panel,
            width=2, border_radius=20
        )
        title = title_font.render("ABOUT", True, WHITE)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 100)))
        for i, line in enumerate(ABOUT):
            text = line_font.render(line, True, WHITE)
            screen.blit(text, text.get_rect(center=(WIDTH // 2, 220 + i * 40)))
        pygame.display.update()
        clock.tick(60)


def main():
    pygame.mixer.init()
    try:
        screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )
        pygame.display.set_caption("Fly-in")
        video = cv2.VideoCapture(
            "graphics/battlefield.mp4"
        )
        about_background = pygame.image.load(
            "graphics/about_bg.png"
        ).convert()
        about_background = pygame.transform.scale(
            about_background, (WIDTH, HEIGHT)
        )
        about_background.set_alpha(100)
        if not video.isOpened():
            raise FileNotFoundError(
                "Cannot load graphics/battlefield.mp4"
            )
    except (pygame.error, FileNotFoundError) as e:
        print(f"Error: {e}")
        pygame.quit()
        sys.exit(1)

    action = run_menu(screen, video)

    pygame.mixer.music.stop()
    video.release()

    if action == 0:
        choose_difficulty(screen)
    elif action == 1:
        run_about(screen, about_background)
    else:
        print("EXIT selected!")

    pygame.quit()


if __name__ == "__main__":
    main()