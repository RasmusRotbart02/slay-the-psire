"""This module implements the 'Gravitational Collapse' attack."""

from __future__ import annotations

import math
import random
from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class GravitationalCollapseAttack(Attack):
    """An attack where amplitudes warp over time, eventually guaranteeing the worst-case scenario."""

    low_dmg: int
    high_dmg: int
    initial_prob: float

    def __init__(self, low_dmg: int, high_dmg: int, initial_prob: float) -> None:
        """Initializes a GravitationalCollapseAttack.

        Args:
            low_dmg (int): The low damage alternative (safe path).
            high_dmg (int): The critical singularity damage.
            initial_prob (float): Starting probability of hitting the low damage outcome.
        """
        self.low_dmg = low_dmg
        self.high_dmg = high_dmg
        self.initial_prob = initial_prob

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        # We need a dynamic presentation of the current state vector based on the game context if available.
        # For display simplicity in the intent phase, we calculate a standard visual representation:
        renderer.draw_text(x, y, f"🕳 │ψ(t)❭ ➔ │{self.high_dmg}❭", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        dilation = getattr(user, "dilation_factor", 0.0)

        # Warp calculation: As dilation -> 1.0, current_low_prob drops to 0
        current_low_prob = max(0.0, self.initial_prob * (1.0 - dilation))
        current_high_prob = 1.0 - current_low_prob

        # Turn probabilities back into quantum amplitude representations (sqrt(p))
        low_amp = math.sqrt(current_low_prob)
        high_amp = math.sqrt(current_high_prob)

        # Log the state vector superposition to match your game's quantum flavor text style
        game_data.battle_manager.log_action(
            f"State Vector: {low_amp:.2f}│{self.low_dmg}❭ + {high_amp:.2f}│{self.high_dmg}❭"
        )

        # Wavefunction collapses!
        chosen_damage = random.choices(
            [self.low_dmg, self.high_dmg],
            weights=[current_low_prob, current_high_prob]
        )[0]

        game_data.battle_manager.log_action(f"{user.name} crushes the timeline for {chosen_damage} damage!", color=Color.light_red)
        game_data.player_character.take_damage(chosen_damage)