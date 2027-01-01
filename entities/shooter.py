"""Shooter entity module."""


class Shooter:
    """Represents the player taking the free-kick or penalty.

    Stores the shooter's pitch position, current animation/action state, and
    the shot parameters (aim angle, power, sweet-spot status) being prepared.

    Demonstrates **Encapsulation**: bundles all shooter-specific data and
    actions into one self-contained class.
    """

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        """Initialize the shooter at a given pitch position.

        Args:
            x: Horizontal position on the pitch.
            y: Vertical/depth position on the pitch.
        """
        self.x = x
        self.y = y
        self.state = "IDLE"
        self.aim_angle = 0.0
        self.shot_power = 0.0
        self.is_sweet_spot = False

    def set_position(self, x: float, y: float) -> None:
        """Place the shooter at a new spot on the pitch."""
        # TODO: Update self.x and self.y from PlacementScene selection.
        pass

    def prepare_shot(self, aim_angle: float, shot_power: float, is_sweet_spot: bool = False) -> None:
        """Store the locked-in aim and power parameters before kicking."""
        # TODO: Save shot parameters and transition shooter state.
        pass

    def take_shot(self, ball) -> None:
        """Trigger the kick action and launch the provided Ball instance.

        Args:
            ball: The Ball object to kick.
        """
        # TODO: Call ball.kick(...) using stored shot parameters and update state.
        pass

    def update(self, dt: float) -> None:
        """Update the shooter's run-up or kick animation state.

        Args:
            dt: Elapsed time in seconds since the previous frame.
        """
        # TODO: Advance shooter animation timers/frames.
        pass

    def draw(self, surface) -> None:
        """Render the shooter on the given display surface.

        Args:
            surface: The pygame Surface to draw onto.
        """
        # TODO: Draw the shooter placeholder shape or sprite.
        pass
