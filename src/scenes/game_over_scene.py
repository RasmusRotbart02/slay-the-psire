"""This module specializes the "game_over" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.rendering import BoxStyle, TextAlign

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.rendering import Renderer

# Student-TODO Add interesting statistics etc. to the game over scene.


class GameOverScene(scenes.Scene):
    """Specializes the "game_over" scene."""

    floor_reached: int

    def __init__(self) -> None:
        """Initialize the game over scene."""
        self.floor_reached = 0

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        self.floor_reached = game_manager.game_data.room_index

    @override
    def reset(self) -> None:
        self.floor_reached = 0

    @override
    def draw(self, renderer: Renderer) -> None:
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_text(renderer.width // 2, 12, "Vanquished!", text_align=TextAlign.center)
        renderer.draw_text(
            renderer.width // 2, 15, f"You reached Floor {self.floor_reached}", text_align=TextAlign.center
        )
        renderer.set_prompt("Press [Enter] to return to the start menu ")

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        input()
        game_manager.change_scene("start")
