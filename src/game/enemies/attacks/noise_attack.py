"""This module implements the 'Noise' attack."""

from __future__ import annotations

from typing import TYPE_CHECKING, override
import random

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class NoiseAttack(Attack):
    """Represents the 'Noise Attack' attack, which applies random noise to the users qubit."""

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_text(x, y, "꩜ Noise", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        random_gate = random.choice([SingleQubitGate.X, SingleQubitGate.H, SingleQubitGate.Z])
        target_idx = game_data.battle_manager.enemies.index(user)
        game_data.battle_manager.quantum_state.apply_single_qubit_gate(
            random_gate,
            target_idx
        )
        game_data.battle_manager.log_action(f"{user.name} applied random noise.", color=Color.light_magenta)