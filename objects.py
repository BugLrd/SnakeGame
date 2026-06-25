import random

import pygame

from constants import BORDER_WIDTH, CELL_SIZE, HEIGHT, WIDTH


class Snake:
    def __init__(self):
        self.body = [(100, 100), (80, 100), (60, 100), (40, 100)]
        self.speed = 25
        self.direction = (CELL_SIZE, 0)

    def change_direction(self, new_direction):
        if (self.direction[0] * -1, self.direction[1] * -1) != new_direction:
            self.direction = new_direction

    def move_snake(self):
        head_x, head_y = self.body[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)
        self.body.insert(0, new_head)

    def grow_snake(self):
        pass

    def shrink_snake(self):
        self.body.pop()

    def collision_with_self(self):
        return self.body[0] in self.body[1:]


class Food:
    def __init__(self) -> None:
        self.position = (0, 0)
        self.respawn_food()

    def respawn_food(self):
        self.position = (
            random.randrange(BORDER_WIDTH, WIDTH - BORDER_WIDTH - CELL_SIZE, CELL_SIZE),
            random.randrange(
                BORDER_WIDTH, HEIGHT - BORDER_WIDTH - CELL_SIZE, CELL_SIZE
            ),
        )


class Border:
    def __init__(self):
        self.rect = pygame.Rect(0, 0, WIDTH, HEIGHT)
        self.thickness = BORDER_WIDTH

    def is_outside(self, position):
        x, y = position
        if (
            x < BORDER_WIDTH
            or x > WIDTH - BORDER_WIDTH - CELL_SIZE
            or y < BORDER_WIDTH
            or y > HEIGHT - BORDER_WIDTH - CELL_SIZE
        ):
            return True
        return False
