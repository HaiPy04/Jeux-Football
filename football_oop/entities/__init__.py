"""Entities package containing the core game objects (Ball, Shooter, Goalkeeper)."""

from entities.ball import Ball
from entities.goalkeeper import CPUGoalkeeper, Goalkeeper
from entities.shooter import Shooter

__all__ = ["Ball", "Shooter", "Goalkeeper", "CPUGoalkeeper"]
