"""This module contains the `Event` abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.game.game_data import GameData
    from src.rendering import Renderer


class Event(ABC):
    """Represents an event that can occur in any given room."""

    name: str
    next_scene: str

    def __init__(self, name: str) -> None:
        """Initialize the event with a name.

        Args:
            name (str): The name of the event.
        """
        super().__init__()
        self.name = name
        self.next_scene = ""

    @abstractmethod
    def render(self, renderer: Renderer) -> None:
        """Render the event.

        Args:
            renderer (Renderer): The renderer to use.
        """

    @abstractmethod
    def select(self, selection: str, game_data: GameData) -> None:
        """Handle the selection made by the player.

        Args:
            selection (str): The selected option.
            game_data (GameData): The game data.
        """

    @abstractmethod
    def copy(self) -> Event:
        """Return a copy of the event.

        Typically, the subclasses should be able to override this method simply by calling their own constructors.

        Returns:
            Event: A copy of the event.
        """
