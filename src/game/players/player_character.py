"""This module contains the `PlayerCharacter` abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
import random

MAX_HAND_SIZE = 5

if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.cards.deck import Deck
    from src.rendering import Renderer


class PlayerCharacter(ABC):
    """An abstract base class represents a playable character in the game.

    This class provides both general statistics about the player character (starting deck, max health, etc.),
    as well as in-game information (current deck, hand, discard pile, energy, block, etc.)

    Specific characters can implement their own behavior and abilities.
    """

    character_id: int
    name: str
    max_health: int
    current_health: int

    full_deck: Deck
    current_deck: Deck | None
    current_hand: list[Card]
    current_discard_pile: list[Card]

    max_energy: int
    current_energy: int

    current_block: int

    def __init__(self, character_id: int, name: str, max_health: int) -> None:
        """Initialize the `PlayerCharacter`.

        Args:
            character_id (int): The unique identifier of the character.
            name (str): The name of the character.
            max_health (int): The maximum health of the character.
        """
        self.character_id = character_id
        self.name = name
        self.max_health = max_health
        self.current_health = max_health
        self.full_deck = self.get_starting_deck()
        self.max_energy = 3
        self.current_energy = self.max_energy
        self.current_block = 0
        
        self.fidelity = 1.0
        self.fidelity_per_turn = 0.1

    @abstractmethod
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        """Render the player character on the screen.

        Args:
            x (int): The x-coordinate of the top-left corner of the character.
            y (int): The y-coordinate of the top-left corner of the character.
            renderer (Renderer): The renderer to use for rendering the character.
        """

    @abstractmethod
    def get_rendered_size(self) -> tuple[int, int]:
        """Return the size of the rendered player character.

        Returns:
            tuple[int, int]: The width and height of the rendered character.
        """

    @abstractmethod
    def get_starting_deck(self) -> Deck:
        """Return the starting deck for the player character.

        Returns:
            Deck: The starting deck for the player character.
        """

    def start_battle(self) -> None:
        """Start a new battle for the player character."""
        self.current_deck = self.full_deck.copy()
        self.current_deck.shuffle()
        self.current_discard_pile = []
        # Reset is optional
        #self.fidelity = 1.0

    def start_turn(self) -> None:
        """Start a new turn for the player character."""
        assert self.current_deck is not None, "Deck not initialized"

        if len(self.current_deck.cards) < MAX_HAND_SIZE:
            self.current_hand = self.current_deck.draw(len(self.current_deck.cards))
            self.current_deck.cards.extend(self.current_discard_pile)
            self.current_discard_pile = []
            self.current_deck.shuffle()
            self.current_hand.extend(self.current_deck.draw(5 - len(self.current_hand)))
        else:
            self.current_hand = self.current_deck.draw(5)
        self.current_energy = self.max_energy

        self.current_block = 0
        self.fidelity = min(self.fidelity + self.fidelity_per_turn, 1.0)

    def end_turn(self) -> None:
        """End the current turn for the player character."""
        self.current_discard_pile.extend(self.current_hand)
        self.current_hand = []

    def take_damage(self, damage: int) -> None:
        """Take damage from an attack.

        First, the damage is deducted from the player's block.
        If the player has no block, the damage is deducted from their health.

        Args:
            damage (int): The amount of damage to take.
        """
        if self.current_block >= damage:
            self.current_block -= damage
        else:
            self.current_health -= damage - self.current_block
            self.current_block = 0

    def heal(self, amount: int) -> None:
        """Heal the player character.

        Args:
            amount (int): The amount of health to heal.
        """
        self.current_health = min(self.max_health, self.current_health + amount)

    def gate_fails(self) -> bool:
        """Returns True if a gate fails due to low fidelity."""
        return random.random() > self.fidelity
