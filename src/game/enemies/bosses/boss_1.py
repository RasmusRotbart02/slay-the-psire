"""This module implements the 'Entropy Engine' boss."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.entropy_attack import EntropyAttack
from src.game.enemies.bosses.boss import Boss
from src.rendering import Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.rendering import Renderer

ENTROPY_DESCRIPTION = """
Thermodynamic decay detected. The longer the system runs, 
the more chaotic its states become. Cool the room down!
""".strip("\n")

ENTROPY_ICON = """
  . . : : . .
 ⚡  ╭━━━━━╮  ⚡
 ⚡  ┃ ░░░ ┃  ⚡
    ╰━━━━━╯
  · · : : · ·
""".strip("\n")


class EntropyEngineBoss(Boss):
    """'The Entropy Engine' is a boss whose damage increases with systemic noise/entropy."""

    entropy_level: int

    def __init__(self) -> None:
        """Initialize 'The Entropy Engine' boss."""
        self.entropy_level = 0

        super().__init__(
            "Entropy Engine",
            ENTROPY_DESCRIPTION,
            [
                NormalAttack(4),
                EntropyAttack(base_damage=5, scaling_factor=2),
                EntropyAttack(base_damage=2, scaling_factor=4),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, ENTROPY_ICON, color=Color.light_red)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 14, 5

    @override
    def copy(self) -> Enemy:
        return EntropyEngineBoss()

    @override
    def render_icon(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x + 2, y + 2, ENTROPY_ICON, color=Color.red)

    @override
    def use_attack(self, game_data):
        self.entropy_level += 1
        game_data.battle_manager.log_action("The room's Entropy level rises!")
        super().use_attack(game_data)