import pygame
import random
from direction import Direction
from config import CELL_SIZE, WHITE, BLACK, GHOST_SPEED, GHOST_AI_CHANCE

class Ghost:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.original_color = color
        self.direction = random.choice(list(Direction)[:-1])
        self.speed = GHOST_SPEED
        self.move_timer = 0
        
    def update(self, dt, maze, pacman):
        self.move_timer += dt
        if self.move_timer >= self.speed:
            self.move_timer = 0
            self.move(maze, pacman)
    
    def move(self, maze, pacman):
        # Simple AI: move towards Pacman sometimes, random otherwise
        if random.random() < GHOST_AI_CHANCE:
            dx = pacman.x - self.x
            dy = pacman.y - self.y
            
            if abs(dx) > abs(dy):
                self.direction = Direction.RIGHT if dx > 0 else Direction.LEFT
            else:
                self.direction = Direction.DOWN if dy > 0 else Direction.UP
        
        # Try to move in current direction
        next_x = self.x + self.direction.value[0]
        next_y = self.y + self.direction.value[1]
        
        if not maze.is_valid_position(next_x, next_y):
            # Choose a new valid direction
            valid_directions = []
            for direction in [Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT]:
                test_x = self.x + direction.value[0]
                test_y = self.y + direction.value[1]
                if maze.is_valid_position(test_x, test_y):
                    valid_directions.append(direction)
            
            if valid_directions:
                self.direction = random.choice(valid_directions)
            else:
                return
        
        # Move
        self.x += self.direction.value[0]
        self.y += self.direction.value[1]
    
    def draw(self, screen):
        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2
        
        # Draw ghost body
        pygame.draw.circle(screen, self.color, (center_x, center_y - 2), CELL_SIZE // 2 - 2)
        pygame.draw.rect(screen, self.color, 
                        (center_x - CELL_SIZE // 2 + 2, center_y - 2, 
                         CELL_SIZE - 4, CELL_SIZE // 2))
        
        # Draw eyes
        eye_y = center_y - 4
        pygame.draw.circle(screen, WHITE, (center_x - 4, eye_y), 2)
        pygame.draw.circle(screen, WHITE, (center_x + 4, eye_y), 2)
        pygame.draw.circle(screen, BLACK, (center_x - 4, eye_y), 1)
        pygame.draw.circle(screen, BLACK, (center_x + 4, eye_y), 1)