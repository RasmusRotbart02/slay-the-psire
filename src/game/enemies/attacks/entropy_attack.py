"""This module implements the 'Entropy' scaling attack."""

from __future__ import annotations

import random
from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class EntropyAttack(Attack):
    """Represents an attack that scales dramatically based on the boss's current entropy level."""

    base_damage: int
    scaling_factor: int

    def __init__(self, base_damage: int, scaling_factor: int) -> None:
        """Initializes an EntropyAttack.

        Args:
            base_damage (int): The starting damage of the attack.
            scaling_factor (int): How much extra damage is added per unit of entropy.
        """
        self.base_damage = base_damage
        self.scaling_factor = scaling_factor

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_text(x, y, f"♨ │{self.base_damage} + {self.scaling_factor}S❭", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        current_entropy = getattr(user, "entropy_level", 0)

        # Formula: Base Damage + (Scaling * S)
        total_damage = self.base_damage + (self.scaling_factor * current_entropy)

        if current_entropy > 3:
            variance = random.randint(-2, 2)
            total_damage = max(1, total_damage + variance)

        game_data.battle_manager.log_action(
            f"{user.name} vents thermal noise (Entropy S={current_entropy})! Dealing {total_damage} damage.",
            color=Color.light_red
        )
        game_data.player_character.take_damage(total_damage)