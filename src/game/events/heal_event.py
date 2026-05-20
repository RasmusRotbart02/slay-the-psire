"""This module contains the `Heal` event."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.events.event import Event

if TYPE_CHECKING:
    from src.game.game_data import GameData
    from src.rendering import Renderer

from src.rendering import Color


class HealEvent(Event):
    """A 'campfire' event that allows the player to heal their character or add a card to their deck."""

    selection_error: str

    def __init__(self) -> None:
        """Initialize the `HealEvent`."""
        super().__init__("Campfire")
        self.selection_error = ""

    @override
    def render(self, renderer: Renderer) -> None:
        y_start = 8
        renderer.draw_text(2, y_start, "On your journey, you find a campfire and a small chest.")
        renderer.draw_text(2, y_start + 1, "What will you do?.")
        renderer.draw_text(2, y_start + 5, "[1] Heal 25% HP")
        renderer.draw_text(2, y_start + 7, "[2] Add a card to your deck")

        renderer.set_prompt("> Choose your action: ", [self.selection_error], [Color.red])

    @override
    def select(self, selection: str, game_data: GameData) -> None:
        if selection == "1":
            game_data.player_character.heal(int(game_data.player_character.max_health // 4))
            self.next_scene = "room"
        elif selection == "2":
            self.next_scene = "card_reward"
        else:
            self.selection_error = "Please select one of the choices!"

    @override
    def copy(self) -> HealEvent:
        return HealEvent()
