"""Goalkeeper entity module containing the base class and CPU subclass."""


class Goalkeeper:
    """Base class representing a goalkeeper defending the goal.

    Demonstrates **Inheritance** and **Polymorphism**: defines the common
    attributes and movement interface shared by every goalkeeper. Subclasses
    such as `CPUGoalkeeper` (and later `HumanGoalkeeper` for 2-player mode)
    override `decide_dive()` to control how dive decisions are made.
    """

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        """Initialize the goalkeeper at the center of the goal line.

        Args:
            x: Starting horizontal position along the goal line.
            y: Starting vertical position.
        """
        self.x = x
        self.y = y
        self.dive_direction = "CENTER"
        self.is_diving = False

    def decide_dive(self, shot_info) -> None:
        """Choose which direction to dive in response to a shot.

        Args:
            shot_info: Data about the incoming shot (e.g., angle, power, sweet_spot).
        """
        # TODO: Override in subclasses (AI logic in CPUGoalkeeper, key input in HumanGoalkeeper).
        pass

    def dive(self, direction: str) -> None:
        """Start diving toward the given direction ('LEFT', 'CENTER', or 'RIGHT')."""
        # TODO: Set dive_direction and is_diving state.
        pass

    def update(self, dt: float) -> None:
        """Move the goalkeeper along the goal line while diving.

        Args:
            dt: Elapsed time in seconds since the previous frame.
        """
        # TODO: Update goalkeeper position and dive animation.
        pass

    def draw(self, surface) -> None:
        """Render the goalkeeper onto the given display surface.

        Args:
            surface: The pygame Surface to draw onto.
        """
        # TODO: Draw goalkeeper placeholder shape or sprite.
        pass

    def reset(self) -> None:
        """Return the goalkeeper to the starting center position."""
        # TODO: Reset position, dive_direction, and is_diving flag.
        pass


class CPUGoalkeeper(Goalkeeper):
    """Computer-controlled goalkeeper that inherits from `Goalkeeper`.

    Demonstrates **Method Overriding**: replaces `decide_dive()` with AI
    reaction logic (including reacting to guaranteed-goal sweet-spot shots).
    """

    def __init__(self, x: float = 0.0, y: float = 0.0, difficulty: str = "normal") -> None:
        """Initialize the CPU goalkeeper with a difficulty setting.

        Args:
            x: Starting horizontal position.
            y: Starting vertical position.
            difficulty: AI difficulty label (e.g., 'easy', 'normal', 'hard').
        """
        super().__init__(x, y)
        self.difficulty = difficulty

    def decide_dive(self, shot_info) -> None:
        """Override parent method to pick a dive direction using CPU logic.

        Args:
            shot_info: Data about the incoming shot (e.g., angle, power, sweet_spot).
        """
        # TODO: Implement CPU dive selection based on difficulty and sweet_spot status.
        pass
