"""Ball entity module."""


class Ball:
    """Represents the football using pseudo-3D coordinates (x, y, z).

    Coordinate convention (placeholder):
        - x: Horizontal position (left/right across the pitch).
        - y: Height off the ground (vertical arc).
        - z: Depth distance toward the goal line.

    Demonstrates **Encapsulation**: the ball owns its position, velocity,
    and flight state, exposing clean methods like `kick()` and `update()`.
    """

    def __init__(self, x: float = 0.0, y: float = 0.0, z: float = 0.0) -> None:
        """Initialize the ball at a starting pseudo-3D position.

        Args:
            x: Starting horizontal coordinate.
            y: Starting height above the ground.
            z: Starting depth coordinate.
        """
        self.x = x
        self.y = y
        self.z = z
        self.vx = 0.0
        self.vy = 0.0
        self.vz = 0.0
        self.in_flight = False

    def kick(self, angle: float, power: float, sweet_spot: bool = False) -> None:
        """Launch the ball using the locked-in shot parameters.

        Args:
            angle: Horizontal aim direction.
            power: Shot strength selected from the PowerBar.
            sweet_spot: True if the player stopped the bar in the green zone.
        """
        # TODO: Convert angle, power, and sweet_spot into initial (vx, vy, vz) velocities.
        pass

    def update(self, dt: float) -> None:
        """Advance the ball's pseudo-3D position over time.

        Args:
            dt: Elapsed time in seconds since the previous frame.
        """
        # TODO: Update (x, y, z) using velocity and apply gravity/drag.
        pass

    def draw(self, surface) -> None:
        """Project the pseudo-3D ball onto the 2D screen and draw it.

        Args:
            surface: The pygame Surface to draw onto.
        """
        # TODO: Map (x, y, z) to screen coordinates and scale size by depth.
        pass

    def reset(self, x: float = 0.0, y: float = 0.0, z: float = 0.0) -> None:
        """Reset the ball back to a stationary starting position."""
        # TODO: Reset coordinates, velocity components, and in_flight flag.
        pass
