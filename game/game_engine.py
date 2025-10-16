import pygame
from .paddle import Paddle
from .ball import Ball
import os

# --- Define the path to your assets folder ---
# This makes sure the game can find your sound files no matter where you run it from.
try:
    # Get the directory where this file (game_engine.py) is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Go up one level to the main project directory
    project_root = os.path.dirname(current_dir)
    # Join the project root with the 'assets' folder name
    assets_path = os.path.join(project_root, 'assets')
except NameError:
    # If __file__ is not defined (e.g., in an interactive environment), use a relative path
    assets_path = 'assets'


# Game Engine

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # Game State
        self.winning_score = 5
        self.winner = None

        # --- Load sounds using the full path ---
        pygame.mixer.init()
        self.paddle_hit_sound = pygame.mixer.Sound(os.path.join(assets_path, "paddle_hit.wav"))
        self.wall_bounce_sound = pygame.mixer.Sound(os.path.join(assets_path, "wall_bounce.wav"))
        self.score_sound = pygame.mixer.Sound(os.path.join(assets_path, "score.wav"))

    def handle_input(self):
        # Stop handling input if there's a winner
        if self.winner:
            return
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        # Stop updating the game if there's a winner
        if self.winner:
            return

        self.ball.move(self.wall_bounce_sound)
        self.ball.check_collision(self.player, self.ai, self.paddle_hit_sound)

        # Check for scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.score_sound.play()
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.score_sound.play()
            self.ball.reset()

        # Update AI
        self.ai.auto_track(self.ball, self.height)

        # Check for a winner
        if self.player_score >= self.winning_score:
            self.winner = "Player"
        elif self.ai_score >= self.winning_score:
            self.winner = "AI"

    def render(self, screen):
        # If there is a winner, show the game over screen
        if self.winner:
            winner_text = self.font.render(f"{self.winner} Wins!", True, WHITE)
            replay_text = self.font.render("Press SPACE to play again", True, WHITE)
            screen.blit(winner_text, (self.width // 2 - winner_text.get_width() // 2, self.height // 2 - 50))
            screen.blit(replay_text, (self.width // 2 - replay_text.get_width() // 2, self.height // 2))
        else:
            # Draw paddles and ball
            pygame.draw.rect(screen, WHITE, self.player.rect())
            pygame.draw.rect(screen, WHITE, self.ai.rect())
            pygame.draw.ellipse(screen, WHITE, self.ball.rect())
            pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

            # Draw score
            player_text = self.font.render(str(self.player_score), True, WHITE)
            ai_text = self.font.render(str(self.ai_score), True, WHITE)
            screen.blit(player_text, (self.width//4, 20))
            screen.blit(ai_text, (self.width * 3//4, 20))

    def reset_game(self):
        self.player_score = 0
        self.ai_score = 0
        self.winner = None
        self.ball.reset()

