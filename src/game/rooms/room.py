"""This module contains the `Room` abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.game.game_data import GameData
    from src.rendering import Renderer


class Room(ABC):
    """Represents all important information about a room in the game."""

    room: str

    def __init__(self, name: str) -> None:
        """Initialize the room.

        Args:
            name (str): The name of the room.
        """
        self.name = name

    @abstractmethod
    def render(self, game_data: GameData, renderer: Renderer) -> None:
        """Render the room.

        Args:
            game_data (GameData): The game data.
            renderer (Renderer): The renderer.
        """

    @abstractmethod
    def select(self, selection: str, game_data: GameData) -> None:
        """Select an option in the room from the user's input.

        Args:
            selection (str): The selected option.
            game_data (GameData): The game data.
        """

    @abstractmethod
    def copy(self) -> Room:
        """Return a copy of the room.

        Returns:
            Room: A copy of the room.
        """
