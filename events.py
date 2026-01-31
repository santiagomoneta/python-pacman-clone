import pygame
from direction import Direction

class EventHandler:
    def __init__(self, game):
        self.game = game
        self.key_bindings = {
            pygame.K_UP: Direction.UP,
            pygame.K_DOWN: Direction.DOWN,
            pygame.K_LEFT: Direction.LEFT,
            pygame.K_RIGHT: Direction.RIGHT,
            pygame.K_SPACE: 'restart',
            pygame.K_ESCAPE: 'quit'
        }
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                return self.handle_key_press(event.key)
        return True
    
    def handle_key_press(self, key):
        if key not in self.key_bindings:
            return True
        
        action = self.key_bindings[key]
        
        if action == 'quit':
            return False
        elif action == 'restart':
            if self.game.game_over or self.game.win:
                self.game.reset_game()
        elif isinstance(action, Direction):
            if not (self.game.game_over or self.game.win):
                self.game.pacman.set_direction(action)
        
        return True
    
    def add_key_binding(self, key, action):
        """Add or modify a key binding"""
        self.key_bindings[key] = action
    
    def remove_key_binding(self, key):
        """Remove a key binding"""
        if key in self.key_bindings:
            del self.key_bindings[key]