"""This module implements the 'SYdg Gate' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card
from src.quantum.quantum_state import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class SYdgGateCard(Card):
    """Represents the 'SYdg Gate' card, which applies an SXdg gate to a target enemy's qubit."""

    def __init__(self) -> None:
        """Initializes the 'SYdg Gate' card."""
        super().__init__("SYdg Gate", "Apply SYdg to 1", 0)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        # Get the idx of the enemy to be attacked
        target_idx = game_data.battle_manager.enemies.index(targets[0])
        game_data.battle_manager.quantum_state.apply_single_qubit_gate(
            SingleQubitGate.SYdg,
            target_idx
        )

    @override
    def get_num_targets(self) -> int:
        return 1

    @override
    def copy(self) -> Card:
        return SYdgGateCard()