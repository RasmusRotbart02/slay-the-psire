"""This module implements the 'Superconductor' boss."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack
from src.game.enemies.attacks.noise_attack import NoiseAttack
from src.game.enemies.bosses.boss import Boss
from src.rendering import Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.rendering import Renderer

SUPERCONDUCTOR_DESCRIPTION = """
The qubits in the boss room are very noisy. Consider
bringing RESETS to reduce idle time.
""".strip("\n")

SUPERCONDUCTOR_ICON = """

║╰╯╰╯╰╯╰╯╰╯║
╚═╗      ╔═╝
  ╚═╗  ╔═╝
    ╚══╝
""".strip("\n")


class SuperconductorBoss(Boss):
    """'Super Conductor' is a boss that applies noise with each turn."""

    def __init__(self) -> None:
        """Initialize the 'Super Conductor' boss."""
        super().__init__(
            "Super Conductor",
            SUPERCONDUCTOR_DESCRIPTION,
            [
                NormalAttack(6),
                SuperpositionAttack([15, 2], [0.707, 0.707]),
                SuperpositionAttack([10, 5], [0.707, 0.707]),
            ],
        )
        self.noise_attack = NoiseAttack()
        self.invalid_selection = None

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, SUPERCONDUCTOR_ICON, color=Color.light_magenta)
        pass  # TODO

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 14, 5 # TODO

    @override
    def copy(self) -> Enemy:
        return SuperconductorBoss()

    @override
    def render_icon(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x + 2, y + 2, SUPERCONDUCTOR_ICON, color=Color.yellow)

    @override
    def use_attack(self, game_data):
        super().use_attack(game_data)
        self.noise_attack.use(self, game_data)
