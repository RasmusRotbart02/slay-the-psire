"""This module implements the 'X-Spider' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.x_flip_attack import XFlipAttack
from src.game.enemies.attacks.z_flip_attack import ZFlipAttack
from src.game.enemies.enemy import Enemy
from src.rendering import Color

if TYPE_CHECKING:
    from src.rendering import Renderer

PAULI_PARASITE_TEXT = r"""
     \  \  
     |__/ _   .-.
    (o_o)(_`>(   )
     { }//||\\`-'
""".strip("\n")  # Credit: https://www.asciiart.eu/animals/insects/ants


class PauliParasiteEnemy(Enemy):
    """'Pauli-Parasite' is a normal enemy that can use different attacks and applies a random Pauli gate to itself."""

    def __init__(self) -> None:
        """Initialize the 'Pauli-Parasite' enemy."""
        super().__init__(
            "Pauli-Parasite",
            [
                NormalAttack(12),
                XFlipAttack(),
                ZFlipAttack(),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, PAULI_PARASITE_TEXT, color=Color.light_gray)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 14, 4

    @override
    def copy(self) -> Enemy:
        return PauliParasiteEnemy()
