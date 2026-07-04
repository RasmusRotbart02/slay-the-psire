"""This module contains the Deck class."""

from __future__ import annotations

import random
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence

    from src.game.cards.card import Card


class Deck:
    """Represents a deck of cards."""

    cards: list[Card]

    def __init__(self, cards: Sequence[Card]) -> None:
        """Initialize a new deck with the given cards.

        Args:
            cards (Sequence[Card]): The cards to initialize the deck with.
        """
        self.cards = list(cards)

    def shuffle(self) -> None:
        """Shuffle the deck."""
        random.shuffle(self.cards)

    def copy(self) -> Deck:
        """Return a copy of the deck.

        Returns:
            Deck: A copy of the deck.
        """
        return Deck(self.cards.copy())

    def draw(self, count: int) -> list[Card]:
        """Draw the given number of cards from the deck.

        Args:
            count (int): The number of cards to draw.

        Returns:
            list[Card]: The drawn cards.
        """
        if count <= 0:
            return []

        drawn_cards: list[Card] = []
        for _ in range(min(count, len(self.cards))):
            drawn_cards.append(self.cards.pop())
        return drawn_cards
