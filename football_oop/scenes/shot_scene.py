"""3rd-person shooting scene module."""

from scenes.base_scene import BaseScene


class ShotScene(BaseScene):
    """3rd-person view behind the shooter for taking a free-kick or penalty.

    Manages the shot lifecycle state machine:
        AIMING -> POWERING -> SHOOTING -> RESULT

    Demonstrates **Composition** by coordinating `Ball`, `Shooter`,
    `Goalkeeper`, `AimIndicator`, and `PowerBar` objects inside one scene.
    """

    STATE_AIMING = "AIMING"
    STATE_POWERING = "POWERING"
    STATE_SHOOTING = "SHOOTING"
    STATE_RESULT = "RESULT"

    def __init__(self, game, shooter_position=None) -> None:
        """Initialize the 3rd-person shot scene and its entities/UI placeholders.

        Args:
            game: The active Game instance.
            shooter_position: Optional pitch coordinates passed from PlacementScene.
        """
        super().__init__(game)
        self.shooter_position = shooter_position
        self.state = self.STATE_AIMING
        self.ball = None
        self.shooter = None
        self.goalkeeper = None
        self.aim_indicator = None
        self.power_bar = None
        # TODO: Instantiate Ball, Shooter, CPUGoalkeeper, AimIndicator, and PowerBar.

    def handle_events(self, events) -> None:
        """Handle player inputs according to the current shot state."""
        # TODO: Lock aim in AIMING, lock power in POWERING, and reset/return in RESULT.
        pass

    def update(self, dt: float) -> None:
        """Update active UI widgets, ball flight, and goalkeeper reactions."""
        # TODO: Advance logic based on self.state (AIMING -> POWERING -> SHOOTING -> RESULT).
        pass

    def draw(self, surface) -> None:
        """Render the 3rd-person pitch view, goal, entities, and HUD widgets."""
        # TODO: Draw sky/pitch perspective, goalposts, goalkeeper, ball, shooter, and UI.
        pass

    def reset_shot(self) -> None:
        """Reset entities, UI widgets, and state back to AIMING for a new attempt."""
        # TODO: Reset ball, goalkeeper, aim indicator, power bar, and set state to STATE_AIMING.
        pass
