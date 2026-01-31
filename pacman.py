import pygame
from direction import Direction
from config import CELL_SIZE, YELLOW, BLACK, PACMAN_SPEED

class Pacman:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.direction = Direction.NONE
        self.next_direction = Direction.NONE
        self.speed = PACMAN_SPEED
        self.move_timer = 0
        
    def update(self, dt, maze):
        self.move_timer += dt
        if self.move_timer >= self.speed:
            self.move_timer = 0
            self.move(maze)
    
    def move(self, maze):
        # Try to change direction if requested
        if self.next_direction != Direction.NONE:
            next_x = self.x + self.next_direction.value[0]
            next_y = self.y + self.next_direction.value[1]
            if maze.is_valid_position(next_x, next_y):
                self.direction = self.next_direction
                self.next_direction = Direction.NONE
        
        # Move in current direction
        if self.direction != Direction.NONE:
            next_x = self.x + self.direction.value[0]
            next_y = self.y + self.direction.value[1]
            if maze.is_valid_position(next_x, next_y):
                self.x = next_x
                self.y = next_y
            else:
                self.direction = Direction.NONE
    
    def draw(self, screen):
        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2
        pygame.draw.circle(screen, YELLOW, (center_x, center_y), CELL_SIZE // 2 - 2)
        
        # Draw mouth based on direction
        if self.direction == Direction.RIGHT:
            points = [
                (center_x, center_y),
                (center_x + CELL_SIZE // 3, center_y - CELL_SIZE // 3),
                (center_x + CELL_SIZE // 3, center_y + CELL_SIZE // 3)
            ]
        elif self.direction == Direction.LEFT:
            points = [
                (center_x, center_y),
                (center_x - CELL_SIZE // 3, center_y - CELL_SIZE // 3),
                (center_x - CELL_SIZE // 3, center_y + CELL_SIZE // 3)
            ]
        elif self.direction == Direction.UP:
            points = [
                (center_x, center_y),
                (center_x - CELL_SIZE // 3, center_y - CELL_SIZE // 3),
                (center_x + CELL_SIZE // 3, center_y - CELL_SIZE // 3)
            ]
        elif self.direction == Direction.DOWN:
            points = [
                (center_x, center_y),
                (center_x - CELL_SIZE // 3, center_y + CELL_SIZE // 3),
                (center_x + CELL_SIZE // 3, center_y + CELL_SIZE // 3)
            ]
        else:
            points = []
        
        if points:
            pygame.draw.polygon(screen, BLACK, points)
    
    def set_direction(self, direction):
        self.next_direction = direction