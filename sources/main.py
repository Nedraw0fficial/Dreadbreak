#Projet : Dreadbreak
#Auteurs : Louison GOULARD, Timothé CORMIER

import pygame

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
UNIT = 64
BG_COLOR = (30, 30, 35)


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Dreadbreak")
    clock = pygame.time.Clock()

    player_pos = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    player_speed = 300
    player_size = 40
    half_size = player_size / 2

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        direction = pygame.Vector2(0, 0)
        if keys[pygame.K_UP] or keys[pygame.K_z]:
            direction.y -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            direction.y += 1
        if keys[pygame.K_LEFT] or keys[pygame.K_q]:
            direction.x -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction.x += 1
        if direction.length() > 0:
            direction = direction.normalize()

        player_pos += direction * player_speed * dt

        player_pos.x = pygame.math.clamp(player_pos.x, half_size, SCREEN_WIDTH - half_size)
        player_pos.y = pygame.math.clamp(player_pos.y, half_size, SCREEN_HEIGHT - half_size)

        screen.fill(BG_COLOR)
        player_rect = pygame.Rect(0, 0, player_size, player_size)
        player_rect.center = (round(player_pos.x), round(player_pos.y))
        pygame.draw.rect(screen, (220, 220, 235), player_rect)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()