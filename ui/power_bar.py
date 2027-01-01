"""Power bar UI widget module."""


class PowerBar:
    """Oscillating power meter with a green sweet-spot zone.

    During the POWERING phase of `ShotScene`, the marker moves back and forth
    along the bar. Stopping inside the green sweet-spot zone rewards the player
    with an optimal shot.

    Demonstrates **Encapsulation**: hides the oscillating value, direction,
    and sweet-spot bounds behind clean methods like `start()`, `stop()`, and
    `is_in_sweet_spot()`.
    """

    def __init__(
        self,
        x: int = 0,
        y: int = 0,
        width: int = 200,
        height: int = 24,
        sweet_spot_range: tuple[float, float] = (0.7, 0.85),
    ) -> None:
        """Initialize the power bar geometry, oscillation state, and sweet spot.

        Args:
            x: Top-left x coordinate on screen.
            y: Top-left y coordinate on screen.
            width: Bar width in pixels.
            height: Bar height in pixels.
            sweet_spot_range: Normalized (min, max) bounds for the green zone (0.0 to 1.0).
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.sweet_spot_range = sweet_spot_range
        self.value = 0.0
        self.is_active = False

    def start(self) -> None:
        """Begin oscillating the power bar marker."""
        # TODO: Mark bar active and reset marker direction/value.
        pass

    def stop(self) -> float:
        """Lock the current power value and stop oscillating.

        Returns:
            The locked-in normalized power value (0.0 to 1.0).
        """
        # TODO: Stop oscillation and return self.value.
        pass

    def is_in_sweet_spot(self) -> bool:
        """Check whether the current value falls inside the green sweet-spot zone."""
        # TODO: Return True if sweet_spot_range[0] <= self.value <= sweet_spot_range[1].
        pass

    def update(self, dt: float) -> None:
        """Move the oscillating marker when the power bar is active.

        Args:
            dt: Elapsed time in seconds since the previous frame.
        """
        # TODO: Oscillate self.value between 0.0 and 1.0 over time.
        pass

    def draw(self, surface) -> None:
        """Draw the power bar frame, green sweet-spot zone, and moving marker.

        Args:
            surface: The pygame Surface to draw onto.
        """
        # TODO: Render the bar background, green sweet-spot segment, and cursor.
        pass

    def reset(self) -> None:
        """Reset the power bar back to its initial inactive state."""
        # TODO: Reset self.value to 0.0 and self.is_active to False.
        pass
