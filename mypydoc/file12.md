# Chapter 12: A Ship That Fires Bullets

## Overview
This chapter begins the Alien Invasion project using Pygame, a library for building games with graphics and input handling. It walks through setting up a game window, structuring a project with classes and helper methods, and implementing a player-controlled ship that moves and fires bullets.

## Key Concepts
- **Project planning**: Before coding, define the game’s core behavior. Alien Invasion involves a ship that moves horizontally, shoots bullets, and faces fleets of aliens (built in later chapters).
- **Pygame basics**: **Pygame** manages game windows, drawing, events, and timing. You install it with `pip` and import it to access its modules.
- **Game class structure (`AlienInvasion`)**: A main class manages game resources and behavior. It initializes Pygame, creates the screen, stores settings, and runs the main loop.
- **Surface and screen**: A **surface** is a drawable part of the screen. The main display surface (`self.screen`) represents the whole window; game elements (like the ship) are also surfaces/rects drawn onto it.
- **Event loop**: An **event** is a user action (keypress, mouse, quit). The game listens for events with `pygame.event.get()` and responds (e.g., quit on `pygame.QUIT`).
- **Main game loop**: `run_game()` repeatedly checks events, updates game state, redraws the screen, and controls frame rate.
- **Frame rate control (`Clock`)**: `pygame.time.Clock()` and `clock.tick(60)` limit the loop to a consistent frame rate (e.g., 60 FPS), helping consistent behavior across systems.
- **Settings class**: A **`Settings`** class centralizes configurable values (screen size, colors, speeds). This makes tuning and maintenance easier.
- **Drawing images and rects**: Images are loaded with `pygame.image.load()` and positioned using **rect** objects. Rects provide convenient attributes (`midbottom`, `centerx`, `right`, etc.) for placement and collision logic.
- **Refactoring with helper methods**: Long methods are split into focused helpers (prefixed with `_`), such as `_check_events()` and `_update_screen()`, to improve readability and scalability.
- **Continuous movement with flags**: Instead of moving once per keypress, use boolean flags (`moving_right`, `moving_left`) set on `KEYDOWN` and cleared on `KEYUP`, then update position each loop.
- **Speed as a float**: Store ship position as a float (`self.x`) for finer speed control, while syncing to `rect.x` for drawing.
- **Bounds checking**: Prevent the ship from leaving the screen by checking `rect.right` and `rect.left` before updating position.
- **Shooting bullets with sprites**: Bullets are represented by a `Bullet` class inheriting from `pygame.sprite.Sprite`. Sprites can be managed in `pygame.sprite.Group()` for easy updates and drawing.
- **Project organization**: The project is split into modules: `alien_invasion.py` (game control), `settings.py` (configuration), `ship.py` (ship behavior), and `bullet.py` (bullet behavior), plus an `images/` folder.

## Code Patterns
Basic game window and loop:
```python
import sys
import pygame
from settings import Settings

class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
            self.screen.fill(self.settings.bg_color)
            pygame.display.flip()
            self.clock.tick(60)
```

Ship movement with flags and speed:
```python
class Ship:
    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.rect = self.image.get_rect()
        self.x = float(self.rect.x)
        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x
```

Creating and firing bullets:
```python
from pygame.sprite import Sprite

class Bullet(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.rect = pygame.Rect(0, 0, ai_game.settings.bullet_width,
                                ai_game.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop
        self.y = float(self.rect.y)
```

## Important Details / Gotchas
- **File organization matters**: Keep assets (like `ship.bmp`) in the expected folder (`images/`) and run the main file from the project context so imports work.
- **Coordinate system**: Pygame’s origin `(0, 0)` is the top-left corner; x increases to the right and y increases downward.
- **`pygame.display.flip()` is required**: The screen must be refreshed each loop to show updates.
- **Use helper methods for clarity**: Prefixing with `_` signals methods intended for internal use (e.g., `_check_keydown_events()`).
- **Continuous movement needs KEYDOWN and KEYUP**: Setting a flag on press and clearing on release avoids jerky, single-step movement.
- **Use separate `if` checks for left/right**: This handles cases where both keys are pressed and prevents priority issues from `elif`.
- **Rects store integers**: Track precise position in a float (`self.x`) and then assign back to `self.rect.x`.
- **Fullscreen mode caveat**: In fullscreen, provide a quit shortcut (like `Q`) because window controls may not be available.
- **Bullets are removed when off-screen**: In the full implementation (continued in the text), old bullets should be cleaned up to avoid wasting memory and processing.
- **Group updates/draws**: `Group.update()` calls `update()` on each sprite; drawing bullets requires iterating `bullets.sprites()` and calling their draw method.

## Key Takeaways
- Pygame games are built around a main loop that processes events, updates state, and redraws the screen.
- Centralizing settings and splitting code into modules/classes makes a growing game easier to manage.
- Refactoring into helper methods early keeps the codebase readable as features are added.
- Smooth ship control comes from movement flags, per-frame updates, speed settings, and boundary checks.
- Sprites and groups provide a clean way to manage many similar objects like bullets.
- This chapter establishes the core architecture that later chapters extend with aliens, collisions, scoring, and gameplay rules.