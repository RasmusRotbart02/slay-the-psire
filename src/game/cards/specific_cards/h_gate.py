"""This module implements the 'H Gate' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card
from src.game.cards.gate_card import GateCard
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class HGateCard(GateCard):
    """Represents the 'H Gate' card, which applies an H gate to a target enemy's qubit."""

    def __init__(self) -> None:
        """Initializes the 'H Gate' card."""
        super().__init__("H Gate", "Apply H to 1", 1)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        # Get the idx of the enemy to be attacked
        target_idx = game_data.battle_manager.enemies.index(targets[0])
        self._apply_with_fidelity(SingleQubitGate.H, target_idx, game_data)

    @override
    def get_num_targets(self) -> int:
        return 1

    @override
    def copy(self) -> Card:
        return HGateCard()