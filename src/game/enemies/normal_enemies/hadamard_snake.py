"""This module implements the 'Hadamard-Snake' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack
from src.game.enemies.attacks.h_blur_attack import HBlurAttack
from src.game.enemies.attacks.fidelity_attack import FidelityAttack
from src.game.enemies.enemy import Enemy
from src.rendering import Color

if TYPE_CHECKING:
    from src.rendering import Renderer


H_SNAKE_TEXT = r"""  
{HH}
\__/
|^|      /\
| |_____/ /
\________/

""".strip("\n")  # Credit: https://ascii.co.uk/art/snake (Peter Bier)


class HadamardSnakeEnemy(Enemy):
    """'Hadamard-Snake' is a normal enemy that puts itself in a superposition using an H Gate."""

    def __init__(self) -> None:
        """Initialize the 'Hadamard-Snake' enemy."""
        super().__init__(
            "Hadamard-Snake",
            [
                SuperpositionAttack([10, 2], [0.707, 0.707]),
                HBlurAttack(),
                FidelityAttack(0.3)
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, H_SNAKE_TEXT, color=Color.green)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 10, 5

    @override
    def copy(self) -> Enemy:
        return HadamardSnakeEnemy()
