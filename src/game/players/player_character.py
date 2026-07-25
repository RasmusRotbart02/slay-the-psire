"""This module contains the `PlayerCharacter` abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
import random
from dataclasses import dataclass


MAX_HAND_SIZE = 5

if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.cards.deck import Deck
    from src.rendering import Renderer


@dataclass
class PlayerStatistics:
    damage_taken: int = 0
    damage_healed: int = 0


class PlayerCharacter(ABC):
    """An abstract base class represents a playable character in the game."""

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
        """Initialize the `PlayerCharacter`."""
        self.character_id = character_id
        self.name = name
        self.max_health = max_health
        self.current_health = max_health
        
        self.current_deck = None
        self.current_hand = []
        self.current_discard_pile = []

        self.max_energy = 3
        self.current_energy = self.max_energy
        self.current_block = 0
        
        self.fidelity = 1.0
        self.fidelity_per_turn = 0.1

        self.full_deck = self.get_starting_deck()
        self.stats = PlayerStatistics()

    @abstractmethod
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        """Render the player character on the screen."""

    @abstractmethod
    def get_rendered_size(self) -> tuple[int, int]:
        """Return the size of the rendered player character."""

    @abstractmethod
    def get_starting_deck(self) -> Deck:
        """Return the starting deck for the player character."""

    def start_battle(self) -> None:
        """Start a new battle for the player character."""
        self.current_deck = self.full_deck.copy()
        self.current_deck.shuffle()
        self.current_discard_pile = []
        self.current_hand = []

    def start_turn(self) -> None:
        """Start a new turn for the player character."""
    
        self.current_discard_pile.extend(self.current_hand)
        self.current_hand = []

        self.draw_cards(MAX_HAND_SIZE)

        self.current_energy = self.max_energy
        self.current_block = 0
        self.fidelity = round(min(self.fidelity + self.fidelity_per_turn, 1.0), 2)

    def end_turn(self) -> None:
        """End the current turn for the player character."""
        self.current_discard_pile.extend(self.current_hand)
        self.current_hand = []

    def take_damage(self, damage: int) -> None:
        """Take damage from an attack."""
        actual_damage = max(0, damage - self.current_block)
        self.stats.damage_taken += actual_damage

        if self.current_block >= damage:
            self.current_block -= damage
        else:
            self.current_health -= damage - self.current_block
            self.current_block = 0


    def heal(self, amount: int) -> None:
        """Heal the player character."""
        actual_heal = min(self.max_health, self.current_health + amount) - self.current_health
        self.stats.damage_healed += actual_heal

        self.current_health = min(self.max_health, self.current_health + amount)

    def gate_fails(self) -> bool:
        """Returns True if a gate fails due to low fidelity."""
        return random.random() > self.fidelity

    def draw_cards(self, count: int) -> None:
        """Draws the specified number of cards into the current hand.
        
        If the draw pile runs out, reshuffles the discard pile into the deck and keeps drawing.
        """
        if self.current_deck is None:
            return

        for _ in range(count):
            if len(self.current_hand) >= MAX_HAND_SIZE:
                break

            if not self.current_deck.cards:
                if not self.current_discard_pile:
                    break

                self.current_deck.cards.extend(self.current_discard_pile)
                self.current_discard_pile.clear()
                self.current_deck.shuffle()

            drawn = self.current_deck.draw(1)
            if drawn:
                self.current_hand.extend(drawn)