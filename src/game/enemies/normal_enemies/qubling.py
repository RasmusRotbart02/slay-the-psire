"""This module implements the 'Qubling' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack

from src.game.enemies.enemy import Enemy

if TYPE_CHECKING:
    from src.rendering import Renderer

QUBLING_TEXT = r"""
    __
 | /  \ |
\_\\XX//_/
  //()\\
  \\  //
""".strip("\n")  # Credit: https://www.asciiart.eu/animals/spiders


class GreenQublingEnemy(Enemy):
    """'Green Qubling' that has a chance to apply the 'Unstable' effect."""

    def __init__(self) -> None:
        """Initialize the 'X-Spider' enemy."""
        super().__init__(
            "X-Spider",
            [
                NormalAttack(4),
                SuperpositionAttack([7, 1], [0.707, 0.707]),
                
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
        return GreenQublingEnemy()
    


class RedQublingEnemy(Enemy):
    """'Red Qubling' is a normal enemy that has a chance to grow and increse its damage."""

    def __init__(self) -> None:
        """Initialize the 'X-Spider' enemy."""
        super().__init__(
            "X-Spider",
            [
                NormalAttack(4),
                SuperpositionAttack([7, 1], [0.707, 0.707]),
                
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
        return GreenQublingEnemy()