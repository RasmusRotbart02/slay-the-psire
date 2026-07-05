"""This module implements the 'Measure Y' card."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.gate_card import GateCard
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData


class MeasureYCard(GateCard):
    """Represents the 'Chiral Observe' card.

    It rotates the target enemy's qubit into the Y-basis using an S_DAGGER gate
    and a Hadamard gate before measuring it. Perfect for executing SX-gate combos!
    """

    def __init__(self) -> None:
        """Initializes the 'Measure Y' card."""
        super().__init__("Y Observe", "Measure 1 in Y-basis", 1)

    @override
    def use(self, targets: list[Enemy], game_data: GameData) -> None:
        assert len(targets) == 1, "Invalid number of targets"
        quantum_state = game_data.battle_manager.quantum_state

        target_idx = game_data.battle_manager.enemies.index(targets[0])

        if hasattr(SingleQubitGate, "S_DAGGER"):
            self._apply_with_fidelity(SingleQubitGate.S_DAGGER, target_idx, game_data)
        elif hasattr(SingleQubitGate, "SDG"):
            self._apply_with_fidelity(SingleQubitGate.SDG, target_idx, game_data)
        else:
            self._apply_with_fidelity(SingleQubitGate.S, target_idx, game_data)
            self._apply_with_fidelity(SingleQubitGate.S, target_idx, game_data)
            self._apply_with_fidelity(SingleQubitGate.S, target_idx, game_data)

        self._apply_with_fidelity(SingleQubitGate.H, target_idx, game_data)

        if quantum_state.measure(target_idx):
            game_data.battle_manager.log_action(f"Collapsed to |-i❭ state! Target neutralized.")
            game_data.battle_manager.kill_enemy(targets[0])
            self._check_collapsed_entangled_enemies(game_data)
        else:
            game_data.battle_manager.log_action(f"Collapsed to |+i❭ state! Target survived.")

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
        return MeasureYCard()