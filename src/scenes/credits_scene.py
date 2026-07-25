"""This module specializes the "credits" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.rendering import BoxStyle, TextAlign

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.rendering import Renderer


class CreditsScene(scenes.Scene):
    """Specializes the "credits" scene."""

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        pass

    @override
    def reset(self) -> None:
        pass

    @override
    def draw(self, renderer: Renderer) -> None:
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_text(renderer.width // 2, 4, "Credits", text_align=TextAlign.center)
        renderer.draw_text(
            2, 6, "We would like to thank the following individuals and entities for their contributions:"
        )

        renderer.draw_text(2, 8, "Development:")
        developers = [
            # Student-TODO (optional): Add your names here
            "Damian Rovara - Technical University of Munich",
            "Leo Richter - Technical University of Munich",
            "Erasmus Peltri - Technical University of Munich"
        ]
        for i, developer in enumerate(developers):
            renderer.draw_text(2, 9 + i + 1, f"    {developer}")

        y_next = 14 + len(developers)

        renderer.draw_text(2, y_next, "ASCII Art:")
        artists = [
            # Student-TODO (optional): Add your names here
            "https://www.asciiart.eu/animals/spiders",
            "Joan G. Stark",
            "https://ascii.co.uk/art/whale",
            "https://ascii.co.uk/art/pisa",
            "https://www.asciiart.eu/animals/insects/other",
            "https://asciiart.website/art/4712",
            "https://asciiart.website/art/642",
            "Erasmus Peltri",
        ]
        for i, artist in enumerate(artists):
            renderer.draw_text(2, y_next + i + 2, f"    {artist}")

        renderer.set_prompt("> Press [ENTER] to return ")

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        input()
        game_manager.change_scene("start")
