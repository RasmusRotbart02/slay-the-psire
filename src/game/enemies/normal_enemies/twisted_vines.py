"""This module implements the 'Twisted Vines' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack
from src.game.enemies.attacks.x_flip_attack import XFlipAttack
from src.game.enemies.enemy import Enemy

if TYPE_CHECKING:
    from src.rendering import Renderer

TWISTED_VINES = r"""
    /\
   / / >
 < \ \
   / / >
  <\ \>
   /_/
""".strip("\n")  # Credit: https://gemini.google.com

class TwistedVinesEnemy(Enemy):
    """'Twisted-Vines' that has a chance to entangle its state."""

    def __init__(self) -> None:
        """Initialize the 'Twisted-Vines' enemy."""
        super().__init__(
            "Twisted Vine",
            [
                # Entangle 
                NormalAttack(4),
                SuperpositionAttack([7, 1], [0.707, 0.707]),
                XFlipAttack(),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, TWISTED_VINES)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 10, 5

    @override
    def copy(self) -> Enemy:
        return TwistedVinesEnemy()