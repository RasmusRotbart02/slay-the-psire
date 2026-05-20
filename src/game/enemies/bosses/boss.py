"""This module contains the `Boss` abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from src.game.enemies.enemy import Enemy

if TYPE_CHECKING:
    from src.game.enemies.attacks.attack import Attack
    from src.rendering import Renderer


class Boss(Enemy, ABC):
    """Represents a boss enemy in the game.

    This class is still an abstract class and should be subclassed to create specific boss enemies.
    """

    description: str

    def __init__(self, name: str, description: str, possible_attacks: list[Attack]) -> None:
        """Initializes a new instance of the Boss class.

        Args:
            name (str): The name of the boss.
            description (str): The description of the boss to show on the 'greeting' screen.
            possible_attacks (list[Attack]): The list of possible attacks for the boss.
        """
        super().__init__(name, possible_attacks)
        self.description = description

    @abstractmethod
    def render_icon(self, x: int, y: int, renderer: Renderer) -> None:
        """Renders the icon of the boss at the specified position.

        Used for the "greetings" scene, where an area of approximately 15x8 is available.

        Args:
            x (int): The x-coordinate of the top-left corner of the icon.
            y (int): The y-coordinate of the top-left corner of the icon.
            renderer (Renderer): The renderer to use.
        """
