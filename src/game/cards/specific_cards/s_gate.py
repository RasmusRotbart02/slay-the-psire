"""This module implements the 'S Gate' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card
from src.game.cards.gate_card import GateCard
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class SGateCard(GateCard):
    """Represents the 'S Gate' card, which applies an S gate to a target enemy's qubit."""

    def __init__(self) -> None:
        """Initializes the 'S Gate' card."""
        super().__init__("S Gate", "Apply S to 1", 0)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        target_idx = game_data.battle_manager.enemies.index(targets[0])
        self._apply_with_fidelity(SingleQubitGate.S, target_idx, game_data)

    @override
    def get_num_targets(self) -> int:
        return 1

    @override
    def copy(self) -> Card:
        return SGateCard()