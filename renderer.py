import pygame
from config import *

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
    
    def clear_screen(self):
        self.screen.fill(BLACK)
    
    def draw_maze(self, maze):
        maze.draw(self.screen)
    
    def draw_pacman(self, pacman):
        pacman.draw(self.screen)
    
    def draw_ghosts(self, ghosts, power_mode, power_timer):
        for ghost in ghosts:
            if not power_mode or int(power_timer * 2) % 2 == 0:
                ghost.draw(self.screen)
            else:
                # Flash during power mode
                original_color = ghost.color
                ghost.color = (100, 100, 255)
                ghost.draw(self.screen)
                ghost.color = original_color
    
    def draw_ui(self, score, screen_height):
        score_text = self.font.render(f"Score: {score}", True, WHITE)
        self.screen.blit(score_text, (10, screen_height - 40))
    
    def draw_game_over(self, screen_width, screen_height):
        game_over_text = self.font.render("GAME OVER! Press SPACE to restart", True, RED)
        text_rect = game_over_text.get_rect(center=(screen_width // 2, screen_height // 2))
        self.screen.blit(game_over_text, text_rect)
    
    def draw_win(self, screen_width, screen_height):
        win_text = self.font.render("YOU WIN! Press SPACE to restart", True, YELLOW)
        text_rect = win_text.get_rect(center=(screen_width // 2, screen_height // 2))
        self.screen.blit(win_text, text_rect)
    
    def draw_score(self, score, screen_width, screen_height):
        score_text = self.font.render(f"Score: {score}", True, WHITE)
        self.screen.blit(score_text, (10, screen_height - 40))
    
    def update_display(self):
        pygame.display.flip()