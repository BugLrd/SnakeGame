import pygame

from constants import CELL_SIZE


class GameState:
    def __init__(self, game):
        self.game = game  # Reference to main game

    def enter(self):
        pass

    def exit(self):
        pass

    def handle_events(self, events):
        pass

    def update(self):
        pass

    def render(self):
        pass


class PlayingState(GameState):
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.game.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.game.change_state(self.game.paused_state)
                elif event.key == pygame.K_UP or event.key == pygame.K_w:
                    self.game.snake.change_direction((0, -CELL_SIZE))
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    self.game.snake.change_direction((0, CELL_SIZE))
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    self.game.snake.change_direction((-CELL_SIZE, 0))
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    self.game.snake.change_direction((CELL_SIZE, 0))

    def update(self):
        self.game.snake.move_snake()
        new_head = self.game.snake.body[0]

        if self.game.border.is_outside(new_head):
            self.game.change_state(self.game.game_over_state)
            return

        if self.game.snake.collision_with_self():
            self.game.change_state(self.game.game_over_state)
            return

        if new_head == self.game.food.position:
            self.game.food.respawn_food()
            # Snake grows by not shrinking
            self.game.score += 10
        else:
            self.game.snake.shrink_snake()

    def render(self):
        self.game.rend.draw_background()
        self.game.rend.draw_border(self.game.border)
        self.game.rend.draw_snake(self.game.snake)
        self.game.rend.draw_food(self.game.food)
        self.game.rend.show_score(self.game.score)
        pygame.display.update()


class PausedState(GameState):
    def __init__(self, game):
        super().__init__(game)
        # Initialize font ONCE
        self.font = pygame.font.SysFont(None, 45)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.game.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.game.change_state(self.game.playing_state)
                elif event.key == pygame.K_r:
                    self.game.reset()
                    self.game.change_state(self.game.playing_state)
                elif event.key == pygame.K_q:
                    self.game.running = False

    def render(self):
        self.game.rend.draw_background()
        self.game.rend.draw_border(self.game.border)
        self.game.rend.draw_snake(self.game.snake)
        self.game.rend.draw_food(self.game.food)
        self.game.rend.show_score(self.game.score)

        # Reuse font
        text = self.font.render(
            "Paused Press <Space> to Resume, R to Reset, Q to quit",
            True,
            (255, 255, 255),
        )
        self.game.screen.blit(
            text,
            (
                self.game.width // 2 - text.get_width() // 2,
                self.game.height // 2 - text.get_height() // 2,
            ),
        )
        pygame.display.update()


class GameOverState(GameState):
    def __init__(self, game):
        super().__init__(game)
        # Initialize fonts ONCE
        self.font_big = pygame.font.SysFont(None, 80)
        self.font_small = pygame.font.SysFont(None, 40)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.game.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.game.reset()
                    self.game.change_state(self.game.playing_state)
                elif event.key == pygame.K_q:
                    self.game.running = False

    def render(self):
        self.game.rend.draw_background()
        self.game.rend.draw_border(self.game.border)
        self.game.rend.show_score(self.game.score)

        # Reuse fonts
        game_over_text = self.font_big.render("GAME OVER", True, (255, 0, 0))
        restart_text = self.font_small.render(
            "Press R to Restart or Q to Quit", True, (255, 255, 255)
        )

        self.game.screen.blit(
            game_over_text,
            (
                self.game.width // 2 - game_over_text.get_width() // 2,
                self.game.height // 3,
            ),
        )
        self.game.screen.blit(
            restart_text,
            (
                self.game.width // 2 - restart_text.get_width() // 2,
                self.game.height // 2,
            ),
        )
        pygame.display.update()
