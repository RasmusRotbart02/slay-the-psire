"""This module contains the `Enemy` abstract base class."""

from __future__ import annotations

import random
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.game.enemies.attacks.attack import Attack
    from src.game.game_data import GameData
    from src.rendering import Renderer


class Enemy(ABC):
    """Represents the base class for all enemies."""

    possible_attacks: list[Attack]
    intended_attack: Attack | None

    def __init__(self, name: str, possible_attacks: list[Attack]) -> None:
        """Initialize the enemy.

        Args:
            name (str): The name of the enemy.
            possible_attacks (list[Attack]): The list of possible attacks for the enemy.
        """
        self.name = name
        self.possible_attacks = possible_attacks
        self.intended_attack = None

    @abstractmethod
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        """Render the enemy at the given position using the provided renderer.

        Args:
            x (int): The x-coordinate of the enemy's position.
            y (int): The y-coordinate of the enemy's position.
            renderer (Renderer): The renderer to use for rendering the enemy.
        """

    @abstractmethod
    def get_rendered_size(self) -> tuple[int, int]:
        """Get the size of the rendered enemy.

        Returns:
            tuple[int, int]: The width and height of the rendered enemy.
        """

    def choose_next_attack(self, attack_index: int = -1) -> Attack:
        """Choose the next attack for the enemy.

        Can be overridden by subclasses to implement custom attack selection logic.

        Args:
            attack_index (int): The index of the attack to choose. Defaults to -1, which chooses a random attack.

        Returns:
            Attack: The chosen attack.
        """
        assert self.possible_attacks, "No possible attacks"
        if attack_index == -1:
            self.intended_attack = random.choice(self.possible_attacks)
        else:
            self.intended_attack = self.possible_attacks[attack_index]
        return self.intended_attack

    def use_attack(self, game_data: GameData) -> None:
        """Use the chosen attack with the provided game data.

        Can be overridden by subclasses to implement custom turn end effects etc.

        Args:
            game_data (GameData): The game data to use for the attack.
        """
        assert self.intended_attack is not None, "No attack chosen"
        self.intended_attack.use(self, game_data)

    def update_entanglement_state(self, game_data: GameData) -> None:
        """Update any entanglement-related state for this enemy.

        Default implementation does nothing; subclasses can override this when
        they need to react to changes in the shared quantum state.
        """
        return None

    @abstractmethod
    def copy(self) -> Enemy:
        """Create a copy of the enemy.

        Typically, the subclasses should be able to override this method simply by calling their own constructors.

        Returns:
            Enemy: The copied enemy.
        """
