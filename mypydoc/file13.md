# Chapter 13: Aliens!

## Overview
This chapter expands Alien Invasion from a single ship demo into a playable shooter by adding an alien fleet, movement patterns, bullet collisions, and game-over conditions. It focuses on managing groups of sprites, detecting collisions, and tracking game state across ship losses.

## Key Concepts
- **Project review and planning**: Before adding features, define clear goals: create one alien, build a fleet, move the fleet, shoot aliens, detect collisions, and end the game when ships run out.
- **`Alien` class (Sprite)**: Like `Ship` and `Bullet`, aliens are managed as sprites. Each alien stores an image, rect, and precise horizontal position for smooth movement.
- **Sprite groups for fleets**: A `pygame.sprite.Group()` holds many aliens, making it easy to update and draw them all at once.
- **Building a fleet with nested loops**: The fleet is created by calculating how many aliens fit horizontally and vertically. A while loop places aliens across a row; nested loops add multiple rows.
- **Spacing and placement math**: Alien width/height determine margins and spacing. Using `rect.size` provides both dimensions conveniently.
- **Refactoring fleet creation**: `_create_fleet()` is simplified by extracting `_create_alien()` to handle creating and positioning one alien. This improves readability and reuse.
- **Fleet movement settings**: Alien speed, fleet drop speed, and fleet direction (`1` for right, `-1` for left) are stored in settings to control behavior consistently.
- **Edge detection and direction changes**: Each alien checks screen edges with `check_edges()`. When any alien hits an edge, the fleet drops down and reverses direction.
- **Centralized fleet updates**: `_update_aliens()` checks edges, then updates all alien positions. This keeps movement logic organized.
- **Bullet-alien collisions**: `pygame.sprite.groupcollide()` detects overlaps between bullet and alien groups and can remove both colliding sprites automatically.
- **Repopulating the fleet**: When all aliens are destroyed, clear remaining bullets and create a new fleet to keep gameplay going.
- **Testing with gameplay tweaks**: Temporarily changing settings (e.g., very wide bullets, faster drop speed) helps test features quickly.
- **Alien-ship collisions**: `pygame.sprite.spritecollideany()` checks whether any alien collided with the ship.
- **Game statistics (`GameStats`)**: A separate class tracks persistent/variable stats like ships left. `reset_stats()` initializes values that can change during play.
- **Responding to hits and bottom collisions**: When the ship is hit or an alien reaches the bottom, decrement ships, clear sprites, recreate the fleet, recenter the ship, and pause briefly.
- **Game active flag**: `game_active` controls which parts of the game run. Events and screen updates may continue, but movement/collisions stop when the game is over.

## Code Patterns
Creating and drawing a fleet:
```python
def _create_fleet(self):
    alien = Alien(self)
    alien_width, alien_height = alien.rect.size
    current_x, current_y = alien_width, alien_height
    while current_y < (self.settings.screen_height - 3 * alien_height):
        while current_x < (self.settings.screen_width - 2 * alien_width):
            self._create_alien(current_x, current_y)
            current_x += 2 * alien_width
        current_x = alien_width
        current_y += 2 * alien_height
```

Alien movement and edge checks:
```python
def check_edges(self):
    screen_rect = self.screen.get_rect()
    return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

def update(self):
    self.x += self.settings.alien_speed * self.settings.fleet_direction
    self.rect.x = self.x
```

Collision handling and fleet reset:
```python
collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
if not self.aliens:
    self.bullets.empty()
    self._create_fleet()
```

## Important Details / Gotchas
- **Use sprite groups effectively**: Groups simplify drawing and updating many aliens/bullets with minimal code.
- **Fleet layout requires careful loop conditions**: Off-by-one spacing or wrong margins can crowd aliens or leave awkward gaps. Adjust margins based on visual results.
- **Indentation in nested loops is critical**: The code that resets `current_x` and increments `current_y` must run after each row, not inside the inner alien-placement loop.
- **Track x as a float**: Like the ship, aliens store precise horizontal position in `self.x` and sync to `rect.x`.
- **Direction toggling uses multiplication**: Multiplying `fleet_direction` by `-1` is a simple way to switch between left and right.
- **Drop once per edge event**: When an edge is detected, change direction after looping through aliens (not per alien) to avoid erratic behavior.
- **Collision cleanup choices**: `groupcollide()`’s boolean args control whether bullets/aliens are removed. This is useful for testing “super bullets.”
- **Remove off-screen bullets**: Bullets that leave the top of the screen should be deleted from the group to keep performance stable.
- **Ship hit response should pause**: A short `sleep()` helps players notice the collision, but the pause happens in code flow—keep game state updates consistent.
- **Check bottom-of-screen aliens**: An alien reaching the bottom should trigger the same consequences as a ship collision.
- **`game_active` gating**: Only update ship/bullets/aliens when active, but keep checking events and refreshing the screen.

## Key Takeaways
- Sprite groups and helper methods make it practical to manage many moving game objects.
- Fleet behavior emerges from simple rules: move horizontally, detect edges, drop, reverse direction.
- Collision detection is central to gameplay and can be handled efficiently with Pygame sprite utilities.
- Separating stats into `GameStats` clarifies game state and supports resets and future scoring.
- A game loop should distinguish between always-on tasks (events/rendering) and active gameplay updates.
- By the end of this chapter, Alien Invasion has a core win/lose loop and is ready for UI and scoring features.