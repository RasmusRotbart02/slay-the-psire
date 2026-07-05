"""This module implements the 'Engergize' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class EnergizeCard(Card):
    """Represents the 'Energize' card which give +1 energy for this turn. 
       Allows the player to cycle faster through the deck. """

    def __init__(self) -> None:
        """Initializes the 'Energize' card."""
        super().__init__("Energize", "+1 energy", 0)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        game_data.player_character.current_energy += 1

    @override
    def get_num_targets(self) -> int:
        return 0

    @override
    def copy(self) -> Card:
        return EnergizeCard()