"""This module implements the 'Bloch' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class BlochCard(Card):
    """Represents the 'Bloch' card, which grants the player 5 block."""

    def __init__(self) -> None:
        """Initializes the 'Bloch' card."""
        super().__init__("Bloch", "Gain 5 block", 1)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        game_data.player_character.current_block += 5

    @override
    def get_num_targets(self) -> int:
        return 0

    @override
    def copy(self) -> Card:
        return BlochCard()
