#Projet : Dreadbreak
#Auteurs : Louison GOULARD, Timothé CORMIER

import pygame
from ability import Dash
from player import Player
from settings import BG_COLOR, FPS, SCREEN_HEIGHT, SCREEN_WIDTH


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Dreadbreak")
    clock = pygame.time.Clock()

    player = Player((SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2), Dash())

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            player.handle_event(event)

        player.update(dt)

        screen.fill(BG_COLOR)
        player.draw(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()