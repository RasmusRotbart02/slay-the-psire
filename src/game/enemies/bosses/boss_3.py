"""This module implements the 'Event Horizon' boss."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.gravitational_collapse_attack import GravitationalCollapseAttack
from src.game.enemies.bosses.boss import Boss
from src.rendering import Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.rendering import Renderer

EVENT_HORIZON_DESCRIPTION = """
Spacetime is warping. As you approach the singularity, 
all quantum states collapse into maximum damage.
""".strip("\n")

EVENT_HORIZON_ICON = """
   .  - ~ -  .
 ╭    .━━━.    ╮
 ╰───┨  ●  ┠───╯
 ┠───┨     ┠───┨
      '━━━'
""".strip("\n")


class EventHorizonBoss(Boss):
    """'The Event Horizon' is a boss that distorts attack probabilities over time."""

    dilation_factor: float

    def __init__(self) -> None:
        """Initialize 'The Event Horizon' boss."""
        self.dilation_factor = 0.0

        super().__init__(
            "Event Horizon",
            EVENT_HORIZON_DESCRIPTION,
            [
                NormalAttack(5),
                GravitationalCollapseAttack(low_dmg=2, high_dmg=25, initial_prob=0.85),
                GravitationalCollapseAttack(low_dmg=0, high_dmg=40, initial_prob=0.95),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, EVENT_HORIZON_ICON, color=Color.light_blue)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 16, 5

    @override
    def copy(self) -> Enemy:
        return EventHorizonBoss()

    @override
    def render_icon(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x + 2, y + 2, EVENT_HORIZON_ICON, color=Color.light_magenta)

    @override
    def use_attack(self, game_data):
        self.dilation_factor = min(1.0, self.dilation_factor + 0.15)
        game_data.battle_manager.log_action("The Event Horizon pulls you closer! Gravitational warping increases.")

        super().use_attack(game_data)