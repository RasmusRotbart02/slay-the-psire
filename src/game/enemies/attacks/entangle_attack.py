"""This module implements the 'Entangle' attack."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer

import random

class EntangleAttack(Attack):
    """Represents the 'Entangle' attack, which entangles one enemy with another."""

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_text(x, y, "꩜ Entangle", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        
        enemies = game_data.battle_manager.enemies
        other_enemies = [e for e in enemies if e is not user]

        if not other_enemies:
            game_data.battle_manager.log_action(f"{user.name} has no target to entangle.")
            return
        
        control_idx = game_data.battle_manager.enemies.index(user)
        target = random.choice(other_enemies)
        target_idx = game_data.battle_manager.enemies.index(target)
        
        game_data.battle_manager.quantum_state.apply_single_qubit_gate(
            SingleQubitGate.H,
            control_idx
        )
        game_data.battle_manager.quantum_state.apply_controlled_gate(
            SingleQubitGate.X,
            control_idx,
            target_idx
        )
        game_data.battle_manager.log_action(f"{user.name} entangles with {target.name}.", color=Color.light_magenta)