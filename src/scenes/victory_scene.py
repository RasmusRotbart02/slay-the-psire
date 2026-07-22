"""This module specializes the "game_over" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.rendering import BoxStyle, TextAlign, Color

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.rendering import Renderer

# Student-TODO Add interesting statistics etc. to the victory scene.


class VictoryScene(scenes.Scene):
    """Specializes the "victory" scene."""

    floor_reached: int
    cards_played: int
    enemies_defeated: int
    damage_taken: int
    damage_healed: int
    final_deck_size: int

    def __init__(self) -> None:
        self.floor_reached = 0
        self.cards_played = 0
        self.enemies_defeated = 0
        self.damage_taken = 0
        self.damage_healed = 0
        self.final_deck_size = 0

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        self.floor_reached = game_manager.game_data.room_index
        # Run
        self.cards_played = game_manager.game_data.stats.cards_played
        self.enemies_defeated = game_manager.game_data.stats.enemies_defeated
        # Player statistics
        player_stats = game_manager.game_data.player_character.stats
        self.damage_taken = player_stats.damage_taken
        self.damage_healed = player_stats.damage_healed
        self.final_deck_size = len(game_manager.game_data.player_character.full_deck.cards)

    @override
    def reset(self) -> None:
        self.cards_played = 0
        self.enemies_defeated = 0
        self.damage_taken = 0
        self.damage_healed = 0
        self.final_deck_size = 0

    @override
    def draw(self, renderer: Renderer) -> None:
        # renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        # renderer.draw_text(renderer.width // 2, 12, "You Win!", text_align=TextAlign.center)
        # renderer.set_prompt("Press [Enter] to return to the start menu ")


        center_x = renderer.width // 2
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_text(center_x, 8, "Victory!", text_align=TextAlign.center, color=Color.green)
        renderer.draw_text(center_x, 10, f"You conquered {self.floor_reached - 1} floors and slayed the Ψre!", text_align=TextAlign.center)
        renderer.draw_line(center_x - 20, 11, center_x + 20, 11, box_style=BoxStyle.double)

        # Print Stats
        offset_x = 10
        renderer.draw_text(center_x - offset_x, 13, f"Cards Played:     {self.cards_played}", text_align=TextAlign.left)
        renderer.draw_text(center_x - offset_x, 14, f"Enemies Defeated: {self.enemies_defeated}", text_align=TextAlign.left)
        renderer.draw_text(center_x - offset_x, 15, f"Damage Taken:     {self.damage_taken}", text_align=TextAlign.left)
        renderer.draw_text(center_x - offset_x, 16, f"Damage Healed:    {self.damage_healed}", text_align=TextAlign.left)
        renderer.draw_text(center_x - offset_x, 17, f"Final Deck Size:  {self.final_deck_size}", text_align=TextAlign.left)
        renderer.set_prompt("Press [Enter] to return to the start menu ")

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        input()
        game_manager.change_scene("start")
