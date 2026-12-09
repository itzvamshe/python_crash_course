# Chapter 14: Scoring

## Overview
This chapter completes the Alien Invasion game by adding a playable start/restart flow, progressive difficulty, and a full scoring system. It introduces a clickable Play button, dynamic speed settings, and a scoreboard that displays score, high score, level, and remaining ships.

## Key Concepts
- **Game start state and Play button**: The game begins inactive (`game_active = False`) and starts when the player clicks a Play button. This gives control over when gameplay begins.
- **Custom `Button` class**: Pygame has no built-in button widget, so a `Button` class draws a rect and renders a text label as an image. The button is centered and drawn only when the game is inactive.
- **Rendering text in Pygame**: `pygame.font` renders text to an image (`font.render()`), which is then blitted to the screen. Antialiasing and colors affect readability.
- **Mouse input detection**: `pygame.MOUSEBUTTONDOWN` events capture clicks. `pygame.mouse.get_pos()` gives the click position, and `rect.collidepoint()` checks if the click is inside the button.
- **Resetting game state**: Starting a new game requires resetting stats, clearing aliens/bullets, creating a new fleet, centering the ship, and hiding the cursor.
- **Preventing accidental restarts**: The Play button should only work when the game is inactive. A flag like `button_clicked` combined with `not self.game_active` prevents unintended resets.
- **Cursor visibility management**: Hide the mouse cursor during active play (`set_visible(False)`) and show it again when the game ends for better UX.
- **Leveling up and dynamic settings**: Settings are split into static (constants) and dynamic (change during play). `initialize_dynamic_settings()` resets speeds and direction; `increase_speed()` scales them up after each cleared fleet.
- **Speed scaling**: A `speedup_scale` (e.g., 1.1) gradually increases difficulty. Values should be tuned for playability.
- **Scoring system (`Scoreboard`)**: A dedicated class tracks and renders score information. It uses the current `stats`, `settings`, and screen to format and position text/images.
- **Points per alien and score updates**: Each alien hit adds points (`alien_points`). When collisions occur, update score and re-render the score image.
- **Scoring all collisions**: Because one bullet can hit multiple aliens (or multiple collisions can happen), loop through `collisions.values()` to award points for every alien hit.
- **Rounding and formatting scores**: Use `round(score, -1)` to round to the nearest 10 and f-string formatting (`{value:,}`) for comma separators.
- **High score tracking**: High score persists across games in memory during the session (not reset in `reset_stats()`). `check_high_score()` updates it when exceeded.
- **Level display**: Level is stored in stats, incremented when a fleet is cleared, and rendered below the score.
- **Lives as ship icons**: Remaining ships are displayed graphically by making `Ship` inherit from `Sprite` and drawing a `Group` of small ship icons in the corner.
- **Refactoring for maintainability**: As features grow, split responsibilities (e.g., scoring prep methods, collision handling) to keep methods focused.

## Code Patterns
Play button creation and click handling:
```python
# In __init__
self.play_button = Button(self, "Play")

# In _check_play_button
button_clicked = self.play_button.rect.collidepoint(mouse_pos)
if button_clicked and not self.game_active:
    self.settings.initialize_dynamic_settings()
    self.stats.reset_stats()
    self.sb.prep_score()
    self.game_active = True
    pygame.mouse.set_visible(False)
```

Speed and scoring progression:
```python
def increase_speed(self):
    """Increase speed settings and alien point values."""
    self.ship_speed *= self.speedup_scale
    self.bullet_speed *= self.speedup_scale
    self.alien_speed *= self.speedup_scale
    self.alien_points = int(self.alien_points * self.score_scale)
```

Scoring collisions and updating the board:
```python
collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
if collisions:
    for aliens in collisions.values():
        self.stats.score += self.settings.alien_points * len(aliens)
    self.sb.prep_score()
    self.sb.check_high_score()
```

Displaying remaining ships as icons:
```python
self.ships = Group()
for ship_number in range(self.stats.ships_left):
    ship = Ship(self.ai_game)
    ship.rect.x = 10 + ship_number * ship.rect.width
    ship.rect.y = 10
    self.ships.add(ship)
```

## Important Details / Gotchas
- **Draw order matters**: Draw the Play button after other elements so it appears on top when inactive.
- **Mouse clicks everywhere are detected**: Always check whether the click collided with the button rect before starting the game.
- **Reset both stats and dynamic settings**: If you only reset stats, speed/points may carry over from the previous game and make restarts inconsistent.
- **Cursor visibility is part of polish**: Hiding/showing the cursor at the right times improves player experience.
- **Score image must be refreshed**: Any time the numeric score/level/high score/ships count changes, call the corresponding `prep_*()` method to re-render the image.
- **Collision dictionaries can contain multiple hits**: Don’t award points only once per collision event; iterate values to count all aliens destroyed.
- **Integer point values**: When scaling points, convert to `int` to keep scores clean.
- **High score persistence scope**: As written, high score persists only while the program runs. Saving to a file is needed for persistence across sessions (suggested exercise).
- **Keep UI aligned**: Score is right-aligned so it can grow leftward; level is placed below score; high score is centered at top.
- **Ship icons require Sprite inheritance**: To use a `Group` for drawing lives, `Ship` must inherit from `pygame.sprite.Sprite` and call `super().__init__()`.

## Key Takeaways
- A simple UI element like a Play button makes the game feel complete and controllable.
- Separating static and dynamic settings enables clean resets and progressive difficulty.
- A scoreboard class keeps display logic organized and easy to extend.
- Good scoring systems account for all hits, format numbers clearly, and track milestones like high score and level.
- Small UX details (cursor hiding, reset behavior, button gating) significantly improve game quality.
- The finished Alien Invasion project demonstrates a full game loop: input, updates, collisions, progression, and feedback.