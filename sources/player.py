#Projet : Dreadbreak
#Auteurs : Louison GOULARD, Timothé CORMIER

import pygame
from settings import (
    ABILITY_KEY,
    PLAYER_COLOR,
    PLAYER_SIZE,
    PLAYER_SPEED,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)


class Player:
    def __init__(self, start_pos, ability):
        self.pos = pygame.Vector2(start_pos)
        self.speed = PLAYER_SPEED
        self.size = PLAYER_SIZE
        self.color = PLAYER_COLOR
        self.ability = ability
        self.facing = pygame.Vector2(1, 0)

    def get_move_direction(self):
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
        return direction

    def apply_movement(self, direction, dt, speed=None):
        move_speed = self.speed if speed is None else speed
        self.pos += direction * move_speed * dt

        half_size = self.size / 2
        self.pos.x = pygame.math.clamp(self.pos.x, half_size, SCREEN_WIDTH - half_size)
        self.pos.y = pygame.math.clamp(self.pos.y, half_size, SCREEN_HEIGHT - half_size)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == ABILITY_KEY:
            self.ability.use(self)

    def update(self, dt):
        self.ability.update(dt)
        if self.ability.active:
            self.ability.update_active(self, dt)
            return

        direction = self.get_move_direction()
        if direction.length() > 0:
            self.facing = direction.copy()
        self.apply_movement(direction, dt)

    def draw(self, screen):
        rect = pygame.Rect(0, 0, self.size, self.size)
        rect.center = (round(self.pos.x), round(self.pos.y))
        pygame.draw.rect(screen, self.color, rect)