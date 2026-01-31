import pygame
import sys
from config import *
from pacman import Pacman
from ghost import Ghost
from maze import Maze
from renderer import Renderer
from events import EventHandler

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Pac-Man Clone")
        self.clock = pygame.time.Clock()
        
        # Initialize subsystems
        self.renderer = Renderer(self.screen)
        self.event_handler = EventHandler(self)
        
        self.reset_game()
    
    def reset_game(self):
        self.maze = Maze()
        self.pacman = Pacman(*PACMAN_START)
        self.ghosts = [
            Ghost(x, y, color) for x, y, color in GHOST_START_POSITIONS
        ]
        self.score = 0
        self.game_over = False
        self.win = False
        self.power_mode = False
        self.power_timer = 0
    
    def update(self, dt):
        if self.game_over or self.win:
            return
        
        # Update power mode
        if self.power_mode:
            self.power_timer -= dt
            if self.power_timer <= 0:
                self.power_mode = False
        
        # Update Pacman
        self.pacman.update(dt, self.maze)
        
        # Check pellet collection
        points = self.maze.eat_pellet(self.pacman.x, self.pacman.y)
        if points == POWER_PELLET_SCORE:  # Power pellet
            self.power_mode = True
            self.power_timer = POWER_MODE_DURATION
        self.score += points
        
        # Update ghosts
        for ghost in self.ghosts:
            ghost.update(dt, self.maze, self.pacman)
        
        # Check ghost collision
        for ghost in self.ghosts:
            if ghost.x == self.pacman.x and ghost.y == self.pacman.y:
                if self.power_mode:
                    # Eat ghost
                    ghost.x = 19
                    ghost.y = 5
                    self.score += GHOST_EAT_SCORE
                else:
                    # Game over
                    self.game_over = True
        
        # Check win condition
        if self.maze.pellets_remaining() == 0:
            self.win = True
    
    def draw(self):
        self.renderer.clear_screen()
        self.renderer.draw_maze(self.maze)
        self.renderer.draw_ghosts(self.ghosts, self.power_mode, self.power_timer)
        self.renderer.draw_pacman(self.pacman)
        self.renderer.draw_score(self.score, SCREEN_WIDTH, SCREEN_HEIGHT)
        
        if self.game_over:
            self.renderer.draw_game_over(SCREEN_WIDTH, SCREEN_HEIGHT)
        elif self.win:
            self.renderer.draw_win(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        self.renderer.update_display()
    
    def run(self):
        running = True
        while running:
            dt = self.clock.tick(60) / 1000.0  # Convert to seconds
            
            running = self.event_handler.handle_events()
            self.update(dt)
            self.draw()
        
        pygame.quit()
        sys.exit()