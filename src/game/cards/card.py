"""This module contains the Card class."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from src.rendering import BoxStyle, TextAlign

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class Card(ABC):
    """An abstract base class representing a card in the game.

    Specific cards must be implemented by subclassing this class and overriding the `use` and `get_num_targets` methods.
    """

    name: str
    description: str
    cost: int

    def __init__(self, name: str, description: str, cost: int) -> None:
        """Initialize a Card instance.

        Args:
            name (str): The name of the card.
            description (str): The description of the card.
            cost (int): The energy cost of the card.
        """
        self.name = name
        self.description = description
        self.cost = cost

    @classmethod
    def get_rendered_size(cls) -> tuple[int, int]:
        """Get the size of the rendered card.

        Returns:
            tuple[int, int]: The width and height of the rendered card.
        """
        width = 11
        height = 7
        return width + 1, height + 1

    def render(self, x: int, y: int, renderer: Renderer) -> tuple[int, int]:
        """Render the card on the screen.

        Args:
            x (int): The x-coordinate of the top-left corner of the card.
            y (int): The y-coordinate of the top-left corner of the card.
            renderer (Renderer): The renderer to use for drawing the card.

        Returns:
            tuple[int, int]: The width and height of the rendered card.
        """
        width = 11
        height = 7
        renderer.draw_box(x, y, width, height, BoxStyle.single)
        renderer.draw_text(x + width // 2, y + 1, self.name, text_align=TextAlign.center)
        renderer.draw_text(x + width // 2, y + 3, f"Cost: {self.cost}", text_align=TextAlign.center)
        renderer.draw_text_multiline(x + 2, y + 5, 8, self.description, text_align=TextAlign.left)
        return width + 1, height + 1

    @abstractmethod
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        """Use the card on the given targets.

        Args:
            targets (list[Enemy]): The targets to use the card on (can be empty).
            game_data (GameData): The game data.
        """

    @abstractmethod
    def get_num_targets(self) -> int:
        """Return the number of targets required for this card.

        Returns:
            int: The number of targets required for this card (0-n).
        """

    @abstractmethod
    def copy(self) -> Card:
        """Return a copy of this card.

        Typically, this is done by calling the constructor of the specific inheriting class.
        """
