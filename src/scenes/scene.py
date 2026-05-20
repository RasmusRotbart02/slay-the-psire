"""This module provides a base class for scenes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.rendering import Renderer


class Scene(ABC):
    """The abstract base class representing scenes for the game.

    The game manager switches between different scenes to decide what menu/content
    should currently be displayed.
    """

    @abstractmethod
    def update(self, game_manager: manager.GameManager) -> None:
        """Update the scene's state.

        Args:
            game_manager: The game manager instance.
        """

    @abstractmethod
    def draw(self, renderer: Renderer) -> None:
        """Draw the scene's content.

        Args:
            renderer: The renderer instance.
        """

    @abstractmethod
    def reset(self) -> None:
        """Reset the scene's state so that it can be reused."""

    @abstractmethod
    def activate(self, game_manager: manager.GameManager) -> None:
        """Called before starting the scene to initialize its state.

        Args:
            game_manager: The game manager instance.
        """
