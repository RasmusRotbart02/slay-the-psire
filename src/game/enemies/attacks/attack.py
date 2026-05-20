"""This module contains the Attack abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class Attack(ABC):
    """Represents an attack that an enemy can use."""

    @abstractmethod
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        """Render the attack at the given position using the given renderer.

        Args:
            x (int): The x-coordinate of the position to render the attack at.
            y (int): The y-coordinate of the position to render the attack at.
            renderer (Renderer): The renderer to use to render the attack.
        """

    @abstractmethod
    def use(self, user: Enemy, game_data: GameData) -> None:
        """Use the attack with the given user.

        Args:
            user (Enemy): The enemy using the attack.
            game_data (GameData): The game data to use.
        """
