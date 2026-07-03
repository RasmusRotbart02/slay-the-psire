"""This module implements the 'Qubling' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack
from src.game.enemies.attacks.fidelity_attack import FidelityAttack

from src.game.enemies.enemy import Enemy
from src.rendering import Color

if TYPE_CHECKING:
    from src.rendering import Renderer

QUBLING_TEXT = r"""

""".strip("\n")  # Credit:


class GreenQublingEnemy(Enemy):
    """'Green Qubling' that has a chance to reduce the players fidelity."""

    def __init__(self) -> None:
        """Initialize the 'X-Spider' enemy."""
        super().__init__(
            "Green Qubling",
            [
                NormalAttack(4),
                FidelityAttack(0.2),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, QUBLING_TEXT, color=Color.light_green)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 10, 5

    @override
    def copy(self) -> Enemy:
        return GreenQublingEnemy()
    


class RedQublingEnemy(Enemy):
    """'Red Qubling' is a normal enemy that grows stronger by each turn."""

    def __init__(self) -> None:
        """Initialize the 'Red Qubling' enemy."""
        self.turn_count = 0
        self.base_damage = 4
        self.growth_per_turn = 3
        super().__init__(
            "Red Qubling",
            [
                NormalAttack(self.base_damage),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, QUBLING_TEXT, color=Color.light_red)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 10, 5

    @override
    def copy(self) -> Enemy:
        return RedQublingEnemy()

    @override
    def choose_next_attack(self, attack_index: int = -1) -> NormalAttack:
        """Increase the attack damage each turn."""
        self.turn_count += 1
        current_damage = int(self.base_damage + (self.turn_count * self.growth_per_turn))
        self.possible_attacks[0] = NormalAttack(current_damage)
        self.intended_attack = self.possible_attacks[0]
        return self.intended_attack