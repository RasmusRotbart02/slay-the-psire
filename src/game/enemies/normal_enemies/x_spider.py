"""This module implements the 'X-Spider' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack
from src.game.enemies.attacks.x_flip_attack import XFlipAttack
from src.game.enemies.enemy import Enemy

if TYPE_CHECKING:
    from src.rendering import Renderer

X_SPIDER_TEXT = r"""
    __
 | /  \ |
\_\\XX//_/
  //()\\
  \\  //
""".strip("\n")  # Credit: https://www.asciiart.eu/animals/spiders


class XSpiderEnemy(Enemy):
    """'X-Spider' is a normal enemy that can use different attacks and apply an X-flip to itself."""

    def __init__(self) -> None:
        """Initialize the 'X-Spider' enemy."""
        super().__init__(
            "X-Spider",
            [
                NormalAttack(4),
                SuperpositionAttack([7, 1], [0.707, 0.707]),
                XFlipAttack(),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, X_SPIDER_TEXT)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 10, 5

    @override
    def copy(self) -> Enemy:
        return XSpiderEnemy()
