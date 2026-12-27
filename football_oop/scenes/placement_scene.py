"""Top-down pitch placement scene module."""

from scenes.base_scene import BaseScene


class PlacementScene(BaseScene):
    """Top-down pitch view where the player chooses where to place the shooter.

    Inherits from `BaseScene` and transitions to `ShotScene` once the player
    confirms a free-kick or penalty spot on the pitch.
    """

    def __init__(self, game) -> None:
        """Initialize the placement scene and selected pitch coordinates.

        Args:
            game: The active Game instance.
        """
        super().__init__(game)
        self.selected_position = None
        # TODO: Define playable pitch bounds and default penalty/free-kick spots.

    def handle_events(self, events) -> None:
        """Handle mouse/keyboard input to position the shooter and confirm."""
        # TODO: Capture click or key input to pick a spot and switch to ShotScene.
        pass

    def update(self, dt: float) -> None:
        """Update hover previews or animations on the top-down pitch."""
        # TODO: Update cursor preview or highlight animations.
        pass

    def draw(self, surface) -> None:
        """Draw the top-down football pitch and shooter placement marker."""
        # TODO: Render pitch lines, penalty box, and selected shooter spot.
        pass
