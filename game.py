import sys

import pygame

from constants import HEIGHT, WIDTH
from game_states import GameOverState, PausedState, PlayingState
from objects import Border, Food, Snake
from renderer import Renderer


class Game:
    def __init__(self):
        pygame.init()
        self.width = WIDTH
        self.height = HEIGHT
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Snake")
        self.clock = pygame.time.Clock()

        # objects
        self.snake = Snake()
        self.food = Food()
        self.border = Border()
        self.rend = Renderer(self.screen)

        # game states
        self.playing_state = PlayingState(game=self)
        self.paused_state = PausedState(game=self)
        self.game_over_state = GameOverState(game=self)

        # game attributes
        self.score = 0
        self.current_state = self.playing_state
        self.running = True

    def change_state(self, new_state):
        self.current_state = new_state

    def reset(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0

    def run(self):
        while self.running:
            self.current_state.handle_events(pygame.event.get())
            self.current_state.update()
            self.current_state.render()
            self.clock.tick(self.snake.speed)
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
