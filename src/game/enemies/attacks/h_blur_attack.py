"""This module implements the 'H-Blur' attack."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color
from src.quantum.gates import SingleQubitGate

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class HBlurAttack(Attack):
    """Represents the 'H Blur' attack, which applies an H Gate to the user's qubit's state."""

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_text(x, y, "꩜ H-Blur", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:

        target_idx = game_data.battle_manager.enemies.index(user)
        game_data.battle_manager.quantum_state.apply_single_qubit_gate(
            SingleQubitGate.H,
            target_idx
        )
        game_data.battle_manager.log_action(f"{user.name} performs an H-Blur.", color=Color.light_magenta)
