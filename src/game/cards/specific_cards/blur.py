"""This module implements the 'Blur' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class BlurCard(Card):
    """Represents the 'Blur' card, which grants the player 3 block and draws one card from the deck."""

    def __init__(self) -> None:
        """Initializes the 'Bloch' card."""
        super().__init__("Blur", "3 block, draw 1", 1)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        game_data.player_character.current_block += 3
        drawn_cards = game_data.player_character.current_deck.draw(1)
        if drawn_cards:
            game_data.player_character.current_hand.extend(drawn_cards)

    @override
    def get_num_targets(self) -> int:
        return 0

    @override
    def copy(self) -> Card:
        return BlurCard()