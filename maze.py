import pygame
from config import CELL_SIZE, BLUE, WHITE

class Maze:
    def __init__(self, level=1):
        from levels import LEVELS
        
        # Load level from levels file
        self.layout = [row[:] for row in LEVELS[level]]
        self.width = len(self.layout[0])
        self.height = len(self.layout)
    
    def is_valid_position(self, x, y):
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return False
        return self.layout[y][x] != 1
    
    def eat_pellet(self, x, y):
        from config import PELLET_SCORE, POWER_PELLET_SCORE
        
        if self.layout[y][x] == 2:
            self.layout[y][x] = 0
            return PELLET_SCORE
        elif self.layout[y][x] == 3:
            self.layout[y][x] = 0
            return POWER_PELLET_SCORE
        return 0
    
    def draw(self, screen):
        for y in range(self.height):
            for x in range(self.width):
                cell = self.layout[y][x]
                rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                
                if cell == 1:  # Wall
                    pygame.draw.rect(screen, BLUE, rect)
                elif cell == 2:  # Pellet
                    center_x = x * CELL_SIZE + CELL_SIZE // 2
                    center_y = y * CELL_SIZE + CELL_SIZE // 2
                    pygame.draw.circle(screen, WHITE, (center_x, center_y), 2)
                elif cell == 3:  # Power pellet
                    center_x = x * CELL_SIZE + CELL_SIZE // 2
                    center_y = y * CELL_SIZE + CELL_SIZE // 2
                    pygame.draw.circle(screen, WHITE, (center_x, center_y), 4)
    
    def pellets_remaining(self):
        count = 0
        for row in self.layout:
            for cell in row:
                if cell == 2 or cell == 3:
                    count += 1
        return count