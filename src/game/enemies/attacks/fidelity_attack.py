"""This module implements the 'Normal' attack."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class FidelityAttack(Attack):
    """Represents a fidelity attack which reduces the players fidelity.
       A low fidelity increases the chance to apply unwanted gates."""
    def __init__(self, amount: float = 0.2) -> None:
        self.amount = amount  

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_text(x, y, f"꩜ Fidelity │{self.amount}❭", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        current_fidelity = game_data.player_character.fidelity
        fidelity_per_turn = game_data.player_character.fidelity_per_turn
        game_data.player_character.fidelity = round(max(current_fidelity - (self.amount + fidelity_per_turn), 0.0), 2)
        game_data.battle_manager.log_action(f"{user.name} reduces fidelity by {int(self.amount*100)}%", color=Color.light_yellow)
        
        