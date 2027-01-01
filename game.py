"""Main game controller module.

Defines the Game class, which owns the main loop, manages switching between
scenes, and tracks the player's score across shots.
"""

import pygame

import settings
from scenes.placement_scene import PlacementScene


class Game:
    """Top-level controller that coordinates the game loop, scenes, and score.

    Demonstrates **Composition**: instead of putting all game code into one
    giant file, Game holds a reference to the currently active Scene object
    and delegates event handling, updates, and drawing to it.
    """

    def __init__(self) -> None:
        """Initialize the game window, clock, active scene, and score counters."""
        pygame.init()
        self.screen = pygame.display.set_mode(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
        )
        pygame.display.set_caption(settings.TITLE)
        self.clock = pygame.time.Clock()

        self.running = False
        self.current_scene = None
        self.goals_scored = 0
        self.shots_taken = 0

        self.change_scene(PlacementScene(self))

    def change_scene(self, new_scene) -> None:
        """Switch the active scene to a new BaseScene subclass instance.

        Args:
            new_scene: The next scene to display and update.
        """
        self.current_scene = new_scene

    def record_shot(self, scored: bool) -> None:
        """Update score tracking after a shot finishes.

        Args:
            scored: True if the shot resulted in a goal, False otherwise.
        """
        self.shots_taken += 1
        if scored:
            self.goals_scored += 1

    def run(self) -> None:
        """Start and run the main game loop until the player quits."""
        self.running = True
        while self.running:
            dt = self.clock.tick(settings.FPS) / 1000.0
            events = pygame.event.get()

            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.running = False

            if self.current_scene is not None:
                self.current_scene.handle_events(events)
                self.current_scene.update(dt)
                self.current_scene.draw(self.screen)

            pygame.display.flip()

        pygame.quit()
