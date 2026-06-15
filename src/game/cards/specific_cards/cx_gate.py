"""This module implements the 'CX Gate' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.card import Card
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class CXGateCard(Card):
    """Represents the 'CX Gate' card, which applies a CX gate to 2 target enemies."""

    def __init__(self) -> None:
        """Initializes the 'CX Gate' card."""
        super().__init__("CX Gate", "Apply CX to 2", 1)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        # Student-TODO: Implement the `use` method for the
        # "cx" card to apply a CX gate to the target qubits.
        
        # Get the idx of the control and target enemy (assuming control has idx 0)
        control_idx = game_data.battle_manager.enemies.index(targets[0])
        target_idx = game_data.battle_manager.enemies.index(targets[1])
        game_data.battle_manager.quantum_state.apply_controlled_gate(
            SingleQubitGate.X,
            control_idx,
            target_idx
        )

    @override
    def get_num_targets(self) -> int:
        return 2

    @override
    def copy(self) -> Card:
        return CXGateCard()
