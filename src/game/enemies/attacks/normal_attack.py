"""This module implements the 'Normal' attack."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer



class NormalAttack(Attack):
    """Represents a normal attack that always does a fixed amount of damage."""

    damage: int

    def __init__(self, damage: int) -> None:
        """Initialize a new normal attack with the given damage.

        Args:
            damage (int): The amount of damage the attack does.
        """
        self.damage = damage

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_text(x, y, f"⚔ │{self.damage}❭", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        game_data.battle_manager.log_action(f"{user.name} attacks for {self.damage}", Color.light_red)
        game_data.player_character.take_damage(self.damage)
