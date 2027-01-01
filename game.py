"""Main game controller module.

Defines the Game class, which owns the main loop, manages switching between
scenes, and tracks the player's score across shots.
"""


class Game:
    """Top-level controller that coordinates the game loop, scenes, and score.

    Demonstrates **Composition**: instead of putting all game code into one
    giant file, Game holds a reference to the currently active Scene object
    and delegates event handling, updates, and drawing to it.
    """

    def __init__(self) -> None:
        """Initialize the game window, clock, active scene, and score counters."""
        self.running = False
        self.current_scene = None
        self.goals_scored = 0
        self.shots_taken = 0
        # TODO: Initialize pygame, create the display surface and clock,
        # and set the initial scene (e.g., PlacementScene).

    def change_scene(self, new_scene) -> None:
        """Switch the active scene to a new BaseScene subclass instance.

        Args:
            new_scene: The next scene to display and update.
        """
        # TODO: Store new_scene as self.current_scene.
        pass

    def record_shot(self, scored: bool) -> None:
        """Update score tracking after a shot finishes.

        Args:
            scored: True if the shot resulted in a goal, False otherwise.
        """
        # TODO: Increment self.shots_taken and, if scored, self.goals_scored.
        pass

    def run(self) -> None:
        """Start and run the main game loop until the player quits."""
        # TODO: Implement the main loop:
        # 1. Tick the clock and calculate delta time (dt).
        # 2. Collect pygame events and pass them to self.current_scene.handle_events().
        # 3. Call self.current_scene.update(dt).
        # 4. Call self.current_scene.draw(screen) and flip the display.
        pass
