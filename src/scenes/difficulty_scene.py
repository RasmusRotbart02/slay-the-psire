
"""This module specializes the "difficulty" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.game.game_data import Difficulty
from src.rendering import BoxStyle, Color, TextAlign 

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.rendering import Renderer


class DifficultyScene(scenes.Scene):

    def __init__(self) -> None:
        self.current_difficulty = Difficulty.NORMAL

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        self.current_difficulty = game_manager.difficulty

    @override
    def reset(self) -> None:
        pass


    @override
    def draw(self, renderer: Renderer) -> None:
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_text(renderer.width // 2, 5, "Select Difficulty", text_align=TextAlign.center)
        

        renderer.draw_text(5, 8,  f"[1] Easy   - {Difficulty.EASY.value} rooms",   color=Color.light_green)
        renderer.draw_text(5, 10, f"[2] Normal - {Difficulty.NORMAL.value} rooms",  color=Color.white)
        renderer.draw_text(5, 12, f"[3] Hard   - {Difficulty.HARD.value} rooms",   color=Color.yellow)
        renderer.draw_text(5, 14, f"[4] Insane - {Difficulty.INSANE.value} rooms", color=Color.red)
        renderer.draw_text(
            renderer.width // 2, 16,
            f"Current: {self.current_difficulty.name}",
            text_align=TextAlign.center,
            color=Color.light_yellow
        )
        renderer.set_prompt("Press [Enter] to go back ")

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        selection = input().lower()
        if selection == "1":
            game_manager.difficulty = Difficulty.EASY
        elif selection == "2":
            game_manager.difficulty = Difficulty.NORMAL
        elif selection == "3":
            game_manager.difficulty = Difficulty.HARD
        elif selection == "4":
            game_manager.difficulty = Difficulty.INSANE
        game_manager.change_scene("start")