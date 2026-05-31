"""This module implements the 'Reset' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class ResetCard(Card):
    """Represents the 'Reset' card, which resets the entire room to the 0 state."""

    def __init__(self) -> None:
        """Initializes the 'Reset' card."""
        super().__init__("Reset", "Reset all enemies in the room to 0 state.", 0)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        game_data.battle_manager.quantum_state.reset_state()

    @override
    def get_num_targets(self) -> int:
        return 1

    @override
    def copy(self) -> Card:
        return ResetCard()