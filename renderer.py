import pygame

BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
YELLOW = (255, 255, 0)
CELL_SIZE = 10


class Renderer:
    def __init__(self, screen):
        self.screen = screen
        # Initialize font ONCE here
        self.score_font = pygame.font.SysFont("Arial", 30)

    def draw_background(self):
        self.screen.fill(BLUE)

    def draw_border(self, border):
        pygame.draw.rect(self.screen, RED, border.rect, border.thickness)

    def draw_snake(self, snake):
        for segment in snake.body:
            pygame.draw.rect(self.screen, YELLOW, (*segment, CELL_SIZE, CELL_SIZE))

    def draw_food(self, food):
        pygame.draw.rect(self.screen, GREEN, (*food.position, CELL_SIZE, CELL_SIZE))

    def show_score(self, score):
        # Reuse the font object
        score_surf = self.score_font.render(f"Score: {score}", True, BLACK)
        self.screen.blit(score_surf, (20, 50))
