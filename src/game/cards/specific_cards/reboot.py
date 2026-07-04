"""This module implements the 'Reboot' card."""

from __future__ import annotations

import random
from typing import TYPE_CHECKING, override

from src.game.cards.card import Card

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class RebootCard(Card):
    """Represents the 'Reboot' card, which discards up to 3 cards from the hand and draws 3 new ones."""

    def __init__(self) -> None:
        """Initializes the 'Reboot' card."""
        super().__init__("Reboot", "Replace 3 cards", 0)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        player = game_data.player_character
        discard_count = min(3, len(player.current_hand))

        if discard_count == 0:
            return

        if len(player.current_deck.cards) < discard_count:
            return
        
        removed_cards = random.sample(player.current_hand, discard_count)
        player.current_hand = [card for card in player.current_hand if card not in removed_cards]
        player.current_discard_pile.extend(removed_cards)

        drawn_cards = player.current_deck.draw(3)
        if drawn_cards:
            player.current_hand.extend(drawn_cards)

    @override
    def get_num_targets(self) -> int:
        return 0

    @override
    def copy(self) -> Card:
        return RebootCard()
