"""This module implements the 'X-Flip' attack."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class XFlipAttack(Attack):
    """Represents the 'X-Flip' attack, which flips the user's qubit's state with an X gate."""

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_text(x, y, "꩜ X-Flip", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        # Student-TODO: Implement the logic for the X-Flip attack
        # so that the enemy flips their own qubit's state with
        # an X gate.
        target_idx = game_data.battle_manager.enemies.index(user)
        game_data.battle_manager.quantum_state.apply_single_qubit_gate(
            SingleQubitGate.X,
            target_idx
        )
        game_data.battle_manager.log_action(f"{user.name} performs an X-Flip.", color=Color.light_magenta)
