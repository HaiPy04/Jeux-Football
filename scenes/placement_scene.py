"""Top-down pitch placement scene module."""

import math
import pygame

import settings
from scenes.base_scene import BaseScene


class PlacementScene(BaseScene):
    """Top-down view of half of a football stadium and pitch.

    Inherits from `BaseScene` and renders the base top-down stadium environment
    (stands, grass stripes, pitch lines, penalty box, center arc, and goal).
    """

    def __init__(self, game) -> None:
        """Initialize the top-down half-stadium geometry and layout.

        Args:
            game: The active Game instance.
        """
        super().__init__(game)
        self.selected_position = None

        # Real-world half-pitch ratio (68m wide x 52.5m half-length)
        pitch_width = 600
        pitch_height = 463
        self.scale = pitch_width / 68.0  # pixels per meter

        # Playable half-pitch rectangle centered horizontally
        pitch_left = (settings.SCREEN_WIDTH - pitch_width) // 2
        pitch_top = 125
        self.pitch_rect = pygame.Rect(pitch_left, pitch_top, pitch_width, pitch_height)

        # Outer turf runoff area surrounding the top, left, and right touchlines
        self.turf_margin_x = 28
        self.turf_margin_top = 34
        self.turf_rect = pygame.Rect(
            self.pitch_rect.left - self.turf_margin_x,
            self.pitch_rect.top - self.turf_margin_top,
            self.pitch_rect.width + self.turf_margin_x * 2,
            settings.SCREEN_HEIGHT - (self.pitch_rect.top - self.turf_margin_top),
        )

        # Precompute key pitch dimensions in pixels
        center_x = self.pitch_rect.centerx

        goal_width = round(7.32 * self.scale)
        goal_depth = round(2.4 * self.scale)
        self.goal_rect = pygame.Rect(
            center_x - goal_width // 2,
            self.pitch_rect.top - goal_depth,
            goal_width,
            goal_depth,
        )

        six_yard_width = round(18.32 * self.scale)
        six_yard_depth = round(5.5 * self.scale)
        self.goal_area_rect = pygame.Rect(
            center_x - six_yard_width // 2,
            self.pitch_rect.top,
            six_yard_width,
            six_yard_depth,
        )

        penalty_width = round(40.32 * self.scale)
        penalty_depth = round(16.5 * self.scale)
        self.penalty_area_rect = pygame.Rect(
            center_x - penalty_width // 2,
            self.pitch_rect.top,
            penalty_width,
            penalty_depth,
        )

        self.penalty_spot = (center_x, self.pitch_rect.top + round(11.0 * self.scale))
        self.center_spot = (center_x, self.pitch_rect.bottom)
        self.circle_radius = round(9.15 * self.scale)

    def handle_events(self, events) -> None:
        """Process events for the top-down stadium base scene."""
        pass

    def update(self, dt: float) -> None:
        """Update scene state (static base view for now)."""
        pass

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the complete top-down view of the half stadium."""
        surface.fill(settings.STADIUM_EXTERIOR)
        self._draw_stadium_stands(surface)
        self._draw_turf_and_stripes(surface)
        self._draw_pitch_lines(surface)
        self._draw_goal(surface)

    def _draw_stadium_stands(self, surface: pygame.Surface) -> None:
        """Draw tiered seating stands around the top, left, and right sides."""
        # Outer concrete bowl wrapping the top half of the stadium
        outer_pad = 12
        stand_outer = pygame.Rect(
            outer_pad,
            outer_pad,
            settings.SCREEN_WIDTH - outer_pad * 2,
            settings.SCREEN_HEIGHT - outer_pad,
        )
        pygame.draw.rect(
            surface,
            settings.STAND_CONCRETE,
            stand_outer,
            border_top_left_radius=48,
            border_top_right_radius=48,
        )

        # Tiered seating rows (drawn back-to-front so inner turf sits cleanly inside)
        tier_count = 7
        row_step = 13
        for tier in range(tier_count):
            inset_x = outer_pad + 10 + tier * row_step
            inset_y = outer_pad + 10 + tier * (row_step - 2)
            radius = max(8, 40 - tier * 5)

            # Walkway band separating the upper and lower tiers
            if tier == 3:
                color = settings.STAND_WALKWAY
            elif tier % 2 == 0:
                color = settings.STAND_SEAT_PRIMARY
            else:
                color = settings.STAND_SEAT_SECONDARY if tier == 1 else settings.STAND_SEAT_LIGHT

            tier_rect = pygame.Rect(
                inset_x,
                inset_y,
                settings.SCREEN_WIDTH - inset_x * 2,
                settings.SCREEN_HEIGHT - inset_y,
            )
            pygame.draw.rect(
                surface,
                color,
                tier_rect,
                border_top_left_radius=radius,
                border_top_right_radius=radius,
            )
            pygame.draw.rect(
                surface,
                settings.STAND_CONCRETE,
                tier_rect,
                width=2,
                border_top_left_radius=radius,
                border_top_right_radius=radius,
            )

        # Stair aisles cutting vertically through the top stand and horizontally through side stands
        aisle_width = 10
        for aisle_x in (250, 390, 570, 710):
            pygame.draw.rect(
                surface,
                settings.STAND_WALKWAY,
                (aisle_x - aisle_width // 2, outer_pad + 10, aisle_width, self.turf_rect.top - (outer_pad + 10)),
            )
        for aisle_y in (220, 355, 490):
            pygame.draw.rect(
                surface,
                settings.STAND_WALKWAY,
                (outer_pad + 10, aisle_y - aisle_width // 2, self.turf_rect.left - (outer_pad + 10), aisle_width),
            )
            pygame.draw.rect(
                surface,
                settings.STAND_WALKWAY,
                (self.turf_rect.right, aisle_y - aisle_width // 2, settings.SCREEN_WIDTH - outer_pad - 10 - self.turf_rect.right, aisle_width),
            )

        # Dark perimeter wall / advertising boards hugging the turf edge
        board_rect = self.turf_rect.inflate(10, 0)
        board_rect.top = self.turf_rect.top - 5
        board_rect.height = settings.SCREEN_HEIGHT - board_rect.top
        pygame.draw.rect(surface, settings.STAND_AD_BOARD, board_rect)

    def _draw_turf_and_stripes(self, surface: pygame.Surface) -> None:
        """Draw the outer grass border and alternating mowed stripes on the pitch."""
        pygame.draw.rect(surface, settings.TURF_BORDER, self.turf_rect)

        stripe_count = 10
        stripe_height = self.pitch_rect.height / stripe_count
        for i in range(stripe_count):
            color = settings.TURF_LIGHT if i % 2 == 0 else settings.TURF_DARK
            top_y = round(self.pitch_rect.top + i * stripe_height)
            bottom_y = round(self.pitch_rect.top + (i + 1) * stripe_height)
            stripe_rect = pygame.Rect(
                self.pitch_rect.left,
                top_y,
                self.pitch_rect.width,
                bottom_y - top_y,
            )
            pygame.draw.rect(surface, color, stripe_rect)

    def _draw_pitch_lines(self, surface: pygame.Surface) -> None:
        """Draw all standard white markings for the top half of a football pitch."""
        line_color = settings.PITCH_LINE
        line_width = 3

        # Outer touchlines, goal line, and halfway line
        pygame.draw.rect(surface, line_color, self.pitch_rect, width=line_width)

        # Penalty area (18-yard box) and goal area (6-yard box)
        pygame.draw.rect(surface, line_color, self.penalty_area_rect, width=line_width)
        pygame.draw.rect(surface, line_color, self.goal_area_rect, width=line_width)

        # Penalty spot
        pygame.draw.circle(surface, line_color, self.penalty_spot, 4)

        # Penalty arc ("D") outside the bottom edge of the penalty box
        dy = self.penalty_area_rect.bottom - self.penalty_spot[1]
        if 0 < dy < self.circle_radius:
            half_angle = math.acos(dy / self.circle_radius)
            self._draw_solid_arc(
                surface,
                line_color,
                self.penalty_spot,
                self.circle_radius,
                1.5 * math.pi - half_angle,
                1.5 * math.pi + half_angle,
                width=line_width,
            )

        # Upper half of the center circle along the halfway line
        self._draw_solid_arc(
            surface,
            line_color,
            self.center_spot,
            self.circle_radius,
            0.0,
            math.pi,
            width=line_width,
        )
        pygame.draw.circle(surface, line_color, self.center_spot, 5)

        # Corner arcs at top-left and top-right corners
        corner_r = 14
        self._draw_solid_arc(
            surface,
            line_color,
            self.pitch_rect.topleft,
            corner_r,
            1.5 * math.pi,
            2.0 * math.pi,
            width=line_width,
        )
        self._draw_solid_arc(
            surface,
            line_color,
            self.pitch_rect.topright,
            corner_r,
            math.pi,
            1.5 * math.pi,
            width=line_width,
        )

    def _draw_solid_arc(
        self,
        surface: pygame.Surface,
        color: tuple[int, int, int],
        center: tuple[int, int],
        radius: int,
        start_angle: float,
        end_angle: float,
        width: int = 3,
        segments: int = 48,
    ) -> None:
        """Draw a gap-free circular arc using connected line segments."""
        cx, cy = center
        points = []
        for i in range(segments + 1):
            t = i / segments
            angle = start_angle + (end_angle - start_angle) * t
            x = cx + radius * math.cos(angle)
            y = cy - radius * math.sin(angle)
            points.append((x, y))
        pygame.draw.lines(surface, color, False, points, width=width)

    def _draw_goal(self, surface: pygame.Surface) -> None:
        """Draw the goal frame and net grid behind the top goal line."""
        # Subtle turf shadow inside the goal footprint
        pygame.draw.rect(surface, settings.GOAL_SHADOW, self.goal_rect)

        # Net grid lines
        grid_step = 7
        for x in range(self.goal_rect.left, self.goal_rect.right + 1, grid_step):
            pygame.draw.line(
                surface,
                settings.GOAL_NET,
                (x, self.goal_rect.top),
                (x, self.goal_rect.bottom),
                1,
            )
        for y in range(self.goal_rect.top, self.goal_rect.bottom + 1, grid_step):
            pygame.draw.line(
                surface,
                settings.GOAL_NET,
                (self.goal_rect.left, y),
                (self.goal_rect.right, y),
                1,
            )

        # Back and side bars of the goal
        pygame.draw.line(
            surface,
            settings.WHITE,
            (self.goal_rect.left, self.goal_rect.bottom),
            (self.goal_rect.left, self.goal_rect.top),
            3,
        )
        pygame.draw.line(
            surface,
            settings.WHITE,
            (self.goal_rect.left, self.goal_rect.top),
            (self.goal_rect.right, self.goal_rect.top),
            3,
        )
        pygame.draw.line(
            surface,
            settings.WHITE,
            (self.goal_rect.right, self.goal_rect.top),
            (self.goal_rect.right, self.goal_rect.bottom),
            3,
        )

        # Goalposts sitting right on the goal line
        pygame.draw.circle(surface, settings.WHITE, (self.goal_rect.left, self.pitch_rect.top), 4)
        pygame.draw.circle(surface, settings.WHITE, (self.goal_rect.right, self.pitch_rect.top), 4)
