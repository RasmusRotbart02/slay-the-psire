"""This module implements the 'Z-Spider' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override
import random

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.z_flip_attack import ZFlipAttack
from src.game.enemies.enemy import Enemy
from src.quantum.gates import InitialState

if TYPE_CHECKING:
    from src.rendering import Renderer

Z_SPIDER_TEXT = r"""
    \\\
    ///.---.
:()(Z)(:::::)
    \\\`---'
    ///
""".strip("\n")  # Credit: Joan G. Stark


class ZSpiderEnemy(Enemy):
    """'Z-Spider' is a normal enemy that can use different attacks and apply an Z-flip to itself."""

    def __init__(self) -> None:
        """Initialize the 'Z-Spider' enemy."""
        self.initial_state = random.choice([
            InitialState.ZERO,
            InitialState.PLUS,
            InitialState.MINUS,
        ])
        super().__init__(
            "Z-Spider",
            [
                NormalAttack(3),
                ZFlipAttack(),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, Z_SPIDER_TEXT)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 13, 5

    @override
    def copy(self) -> Enemy:
        return ZSpiderEnemy()
