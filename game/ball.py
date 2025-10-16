import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self, wall_bounce_sound):
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Check for wall collision and play sound
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            wall_bounce_sound.play()

    def check_collision(self, player, ai, paddle_hit_sound):
        # Check for collision with the player's paddle
        if self.velocity_x < 0:  # Ball is moving left
            if self.rect().colliderect(player.rect()):
                self.velocity_x *= -1
                # Position the ball to the right of the player's paddle to prevent sticking
                self.x = player.x + player.width
                paddle_hit_sound.play()

        # Check for collision with the AI's paddle
        if self.velocity_x > 0:  # Ball is moving right
            if self.rect().colliderect(ai.rect()):
                self.velocity_x *= -1
                # Position the ball to the left of the AI's paddle
                self.x = ai.x - self.width
                paddle_hit_sound.play()

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
