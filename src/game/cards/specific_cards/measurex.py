"""This module implements the 'Measure X' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override
from src.game.cards.gate_card import GateCard
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


# CHANGE THIS: Inherit from GateCard
class MeasureXCard(GateCard):
    """Represents the 'Diagonal Observe' card.

    It rotates the target enemy's qubit into the X-basis using a Hadamard gate
    before measuring it, collapsing the state along the diagonal axis.
    """

    def __init__(self) -> None:
        """Initializes the 'Measure X' card."""
        # GateCard's constructor signature matches Card's: name, description, energy_cost
        super().__init__("X Observe", "Measure 1 in X-basis", 1)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        assert len(targets) == 1, "Invalid number of targets"
        quantum_state = game_data.battle_manager.quantum_state

        # Find the mathematical index of the target qubit
        target_idx = game_data.battle_manager.enemies.index(targets[0])

        # 1. Now self._apply_with_fidelity works perfectly because this IS a GateCard!
        self._apply_with_fidelity(SingleQubitGate.H, target_idx, game_data)

        # 2. Perform the standard measurement collapse on the newly rotated basis
        if quantum_state.measure(target_idx):
            game_data.battle_manager.log_action(f"Collapsed to |-❭ state! Target neutralized.")
            game_data.battle_manager.kill_enemy(targets[0])
            self._check_collapsed_entangled_enemies(game_data)
        else:
            game_data.battle_manager.log_action(f"Collapsed to |+❭ state! Target survived the shift.")

    def _check_collapsed_entangled_enemies(self, game_data: GameData) -> None:
        """After a kill, check if any remaining entangled enemy collapsed due to correlation."""
        quantum_state = game_data.battle_manager.quantum_state
        killed_one = True
        while killed_one:
            killed_one = False
            for enemy in list(game_data.battle_manager.enemies):
                idx = game_data.battle_manager.enemies.index(enemy)
                if quantum_state.get_probability_one(idx) >= 0.999:
                    quantum_state.measure(idx)
                    game_data.battle_manager.kill_enemy(enemy)
                    killed_one = True
                    break

    @override
    def get_num_targets(self) -> int:
        return 1

    @override
    def copy(self) -> Card:
        return MeasureXCard()