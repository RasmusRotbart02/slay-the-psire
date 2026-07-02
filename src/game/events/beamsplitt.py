"""This module contains the `BeamSplitterEvent` class."""

from __future__ import annotations

import random
from typing import TYPE_CHECKING, override

from src.game.events.event import Event
from src.rendering import Color

if TYPE_CHECKING:
    from src.game.game_data import GameData
    from src.rendering import Renderer


class BeamSplitterEvent(Event):
    """A quantum choice event where players put their state vector into a superposition."""

    selection_error: str

    def __init__(self) -> None:
        """Initialize the `BeamSplitterEvent`."""
        super().__init__("The Beam Splitter")
        self.selection_error = ""

    @override
    def render(self, renderer: Renderer) -> None:
        y_start = 6
        renderer.draw_text(2, y_start, "You discover an ancient optical table emitting a pure, coherent laser.")
        renderer.draw_text(2, y_start + 1, "A semi-reflective Beam Splitter sits in the center, humming with power.")
        renderer.draw_text(2, y_start + 2, "Its state vector reads: 1/√2│Transmitted❭ + 1/√2│Reflected❭")

        renderer.draw_text(2, y_start + 4, "       │ ↑ (Transmitted)")
        renderer.draw_text(2, y_start + 5, "   ────╱────")
        renderer.draw_text(2, y_start + 6, " (In)  │ → (Reflected)")

        renderer.draw_text(2, y_start + 9, "[1] Fire a Quantum Pulse (50% chance: Gain max health OR Take 10 damage)")
        renderer.draw_text(2, y_start + 11,
                           "[2] Divert Phase-Shift (Safely add a card to your deck, but lose 3 current HP)")
        renderer.draw_text(2, y_start + 13, "[3] Ignore the apparatus (Leave without tampering)")

        renderer.set_prompt("> Choose your action: ", [self.selection_error], [Color.light_magenta])

    @override
    def select(self, selection: str, game_data: GameData) -> None:
        if selection == "1":
            if random.random() < 0.5:
                game_data.player_character.max_health += 10
                game_data.player_character.heal(10)
                game_data.battle_manager.log_action("The state collapsed into |Transmitted⟩! Max HP increased.")
            else:
                game_data.player_character.take_damage(10)
                game_data.battle_manager.log_action(
                    "The state collapsed into |Reflected⟩! Decoherence caused 10 damage.")

            self.next_scene = "room"

        elif selection == "2":
            game_data.player_character.take_damage(3)
            self.next_scene = "card_reward"

        elif selection == "3":
            self.next_scene = "room"

        else:
            self.selection_error = "Selection out of bounds. Please choose [1], [2], or [3]!"

    @override
    def copy(self) -> BeamSplitterEvent:
        return BeamSplitterEvent()