"""This module implements the GateCard base class for all gate-applying cards."""

from __future__ import annotations
import random
from abc import ABC
from typing import TYPE_CHECKING
from src.game.cards.card import Card
from src.rendering import Color
from src.quantum.gates import SingleQubitGate
if TYPE_CHECKING:
    from src.game.game_data import GameData

class GateCard(Card, ABC):
    """Base class for cards that apply quantum gates with fidelity checks."""

    FIDELITY_FAIL_THRESHOLD = 0.3  # below this threshold there is a chance the gate is canceled completely
    FIDELITY_FAIL_CHANCE = 0.5     # chance the gate is canceled completely

    def _apply_with_fidelity(
        self,
        gate: SingleQubitGate,
        target_idx: int,
        game_data: GameData,
        *,
        control_idx: int | None = None,
    ) -> None:
        player = game_data.player_character

        # Below threshold: chance to do nothing entirely
        if player.fidelity < self.FIDELITY_FAIL_THRESHOLD:
            if random.random() < self.FIDELITY_FAIL_CHANCE:
                game_data.battle_manager.log_action(
                    f"Critical Fidelity! {gate.name} fizzled completely!",
                    color=Color.light_yellow
                )
                return

        # Apply wrong gate
        if player.gate_fails():
            wrong_gate = random.choice([
                SingleQubitGate.X,
                SingleQubitGate.Y,
                SingleQubitGate.Z,
            ])
            if wrong_gate == gate:
                game_data.battle_manager.log_action(
                    f"Low Fidelity! {gate.name} flickered but stabilized.",
                    color=Color.light_yellow
                )
            else:
                game_data.battle_manager.log_action(
                    f"Low Fidelity! {gate.name} became {wrong_gate.name}!",
                    color=Color.light_yellow
                )
            gate = wrong_gate  

        # Apply gate normally
        if control_idx is None:
            game_data.battle_manager.quantum_state.apply_single_qubit_gate(
                gate, target_idx
            )
        else:
            game_data.battle_manager.quantum_state.apply_controlled_gate(
                gate, control_idx, target_idx
            )