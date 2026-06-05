"""This module implements the 'Measure' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class MeasureCard(Card):
    """Represents the 'Measure' card, which measures a target enemy's qubit and kills it if the outcome is 1."""

    def __init__(self) -> None:
        """Initializes the 'Measure' card."""
        super().__init__("Observe", "Measure 1 enemy", 1)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        # Student-TODO: Implement the `use` method for the
        # "measure" card to measure th target's qubit and
        # only kill it if the outcome is 1.
        assert len(targets) == 1, "Invalid number of targets"
        target_idx = game_data.battle_manager.enemies.index(targets[0])
        if game_data.battle_manager.quantum_state.measure(target_idx) == 1.0:
            game_data.battle_manager.kill_enemy(targets[0])


    @override
    def get_num_targets(self) -> int:
        return 1

    @override
    def copy(self) -> Card:
        return MeasureCard()
