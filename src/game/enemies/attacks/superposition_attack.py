"""This module implements the 'Superposition' attack."""

from __future__ import annotations

import random
from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer, Color


class SuperpositionAttack(Attack):
    """Represents a superposition attack that does a random amount of damage based on a set of amplitudes."""

    damages: list[int]
    amplitudes: list[complex | float]

    def __init__(self, damages: list[int], amplitudes: list[complex]) -> None:
        """Initializes a new instance of the SuperpositionAttack class.

        Args:
            damages (list[int]): A list of damage values.
            amplitudes (list[complex]): A list of amplitudes corresponding to each damage value.
        """
        self.damages = damages
        self.amplitudes = amplitudes

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        damage_text = " + ".join([
            f"{_amplitude_to_string(amplitude)}│{damage}❭"
            for (damage, amplitude) in zip(self.damages, self.amplitudes, strict=False)
        ])
        renderer.draw_text(x, y, f"⚔ ({damage_text})", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        probabilities = [abs(amplitude) ** 2 for amplitude in self.amplitudes]
        total_probability = sum(probabilities)
        probabilities = [p / total_probability for p in probabilities]
        assert total_probability > 0, "Total probability must be greater than zero"
        chosen_damage = random.choices(self.damages, weights=probabilities)[0]
        game_data.battle_manager.log_action(f"{user.name} attacks for {chosen_damage}", color=Color.light_red)
        game_data.player_character.take_damage(chosen_damage)


def _amplitude_to_string(amplitude: complex) -> str:
    """Converts a complex number to a string representation.

    Args:
        amplitude (complex): The complex number to convert.

    Returns:
        str: The string representation of the complex number.
    """
    if isinstance(amplitude, complex):
        if amplitude.imag == 0:
            return f"{amplitude.real:.1f}"
        if amplitude.real == 0:
            return f"{amplitude.imag:.1f}i"
        if amplitude.imag < 0:
            return f"{amplitude.real:.1f} - {abs(amplitude.imag):.1f}i"
        return f"{amplitude.real:.1f} + {amplitude.imag:.1f}i"
    return f"{amplitude:.1f}"
