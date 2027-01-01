"""Directional aim indicator UI widget module."""


class AimIndicator:
    """Directional aiming arrow shown during the AIMING phase of `ShotScene`.

    Allows the player to sweep or adjust their shot direction left and right
    before locking in the angle and moving to the power meter.

    Demonstrates **Encapsulation**: manages the aiming angle, sweep limits,
    and locked state internally while exposing simple control methods.
    """

    def __init__(
        self,
        origin_x: int = 0,
        origin_y: int = 0,
        min_angle: float = -45.0,
        max_angle: float = 45.0,
    ) -> None:
        """Initialize the aiming arrow position and allowed angle bounds.

        Args:
            origin_x: Anchor x coordinate (near the ball).
            origin_y: Anchor y coordinate (near the ball).
            min_angle: Leftmost allowed aim angle in degrees.
            max_angle: Rightmost allowed aim angle in degrees.
        """
        self.origin_x = origin_x
        self.origin_y = origin_y
        self.min_angle = min_angle
        self.max_angle = max_angle
        self.angle = 0.0
        self.is_locked = False

    def set_angle(self, angle: float) -> None:
        """Set the aiming angle within the allowed min/max bounds."""
        # TODO: Clamp angle between self.min_angle and self.max_angle.
        pass

    def lock(self) -> float:
        """Lock the current aim direction and return the chosen angle."""
        # TODO: Set self.is_locked = True and return self.angle.
        pass

    def update(self, dt: float) -> None:
        """Update the aiming arrow movement while unlocked.

        Args:
            dt: Elapsed time in seconds since the previous frame.
        """
        # TODO: Sweep or smoothly adjust self.angle based on input/time.
        pass

    def draw(self, surface) -> None:
        """Render the directional aiming arrow onto the display surface.

        Args:
            surface: The pygame Surface to draw onto.
        """
        # TODO: Draw an arrow or dotted line starting at (origin_x, origin_y).
        pass

    def reset(self) -> None:
        """Unlock and recenter the aim indicator for the next shot."""
        # TODO: Reset self.angle to 0.0 and self.is_locked to False.
        pass
