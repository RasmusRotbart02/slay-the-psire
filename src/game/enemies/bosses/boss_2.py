"""This module implements the 'Entangler' boss."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.entangled_attack import EntangledAttack
from src.game.enemies.bosses.boss import Boss
from src.rendering import Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.rendering import Renderer

ENTANGLER_DESCRIPTION = """
Spooky action at a distance. The Entangler binds its fate 
and attacks to your current state. Break the correlation!
""".strip("\n")

ENTANGLER_ICON = """
 ───( )───
    │ │   
 ───( )───
""".strip("\n")


class EntanglerBoss(Boss):
    """'The Entangler' is a boss that uses quantum entangled states to penalize specific player setups."""

    def __init__(self) -> None:
        """Initialize 'The Entangler' boss."""
        super().__init__(
            "The Entangler",
            ENTANGLER_DESCRIPTION,
            [
                NormalAttack(8),
                # State 1: 0.707|12❭|Glitch❭ + 0.707|4❭|Clean❭
                # High damage comes with a heavy debuff, low damage keeps you clean.
                EntangledAttack([12, 4], ["Glitched", "Stable"], [0.707, 0.707]),
                # State 2: A lopsided entanglement state
                EntangledAttack([18, 2], ["Corrupted", "Stable"], [0.6, 0.8]),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, ENTANGLER_ICON, color=Color.cyan)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 14, 4

    @override
    def copy(self) -> Enemy:
        return EntanglerBoss()

    @override
    def render_icon(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x + 2, y + 2, ENTANGLER_ICON, color=Color.light_blue)

    @override
    def use_attack(self, game_data):
        super().use_attack(game_data)