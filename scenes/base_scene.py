"""Base scene module defining the shared interface for all game screens."""


class BaseScene:
    """Parent class for every screen (scene) in the game.

    Demonstrates **Inheritance** and **Polymorphism**: every scene shares the
    same three lifecycle methods (`handle_events`, `update`, `draw`), allowing
    the `Game` loop to run any scene without knowing its specific type.
    """

    def __init__(self, game) -> None:
        """Store a reference to the parent Game controller.

        Args:
            game: The active Game instance used to switch scenes or update score.
        """
        self.game = game

    def handle_events(self, events) -> None:
        """Process user input events (keyboard, mouse, quit) for this frame.

        Args:
            events: A list of pygame events collected during the current frame.
        """
        # TODO: Override in subclasses to handle scene-specific input.
        pass

    def update(self, dt: float) -> None:
        """Advance the scene's state by one frame.

        Args:
            dt: Elapsed time in seconds since the previous frame (delta time).
        """
        # TODO: Override in subclasses to update entities and timers.
        pass

    def draw(self, surface) -> None:
        """Render the scene onto the given display surface.

        Args:
            surface: The pygame Surface representing the game window.
        """
        # TODO: Override in subclasses to draw backgrounds, entities, and UI.
        pass
