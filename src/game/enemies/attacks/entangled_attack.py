"""This module implements the 'Entangled' attack."""

from __future__ import annotations

import random
from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.rendering import TextAlign, Color

if TYPE_CHECKING:
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer


class EntangledAttack(Attack):
    """Represents an attack where damage and a resulting status effect are quantum-entangled."""

    damages: list[int]
    statuses: list[str]
    amplitudes: list[complex | float]

    def __init__(self, damages: list[int], statuses: list[str], amplitudes: list[complex]) -> None:
        """Initializes an EntangledAttack.

        Args:
            damages (list[int]): Possible damage values.
            statuses (list[str]): Status effects tied directly to each damage index.
            amplitudes (list[complex]): Probability amplitudes of the entangled states.
        """
        self.damages = damages
        self.statuses = statuses
        self.amplitudes = amplitudes

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        state_strings = []
        for dmg, status, amp in zip(self.damages, self.statuses, self.amplitudes, strict=False):
            amp_str = self._amplitude_to_string(amp)
            state_strings.append(f"{amp_str}│{dmg}, {status}❭")

        render_text = " + ".join(state_strings)
        renderer.draw_text(x, y, f"⚛ ({render_text})", text_align=TextAlign.center)

    @override
    def use(self, user: Enemy, game_data: GameData) -> None:
        probabilities = [abs(amplitude) ** 2 for amplitude in self.amplitudes]
        total_probability = sum(probabilities)
        probabilities = [p / total_probability for p in probabilities]

        chosen_index = random.choices(range(len(self.damages)), weights=probabilities)[0]

        chosen_damage = self.damages[chosen_index]
        chosen_status = self.statuses[chosen_index]

        game_data.battle_manager.log_action(
            f"{user.name} collapsed the state! You took {chosen_damage} damage and became {chosen_status}.",
            color=Color.light_red
        )
        game_data.player_character.take_damage(chosen_damage)

        if hasattr(game_data.player_character, "apply_status"):
            game_data.player_character.apply_status(chosen_status)

    def _amplitude_to_string(self, amplitude: complex) -> str:
        if isinstance(amplitude, complex):
            if amplitude.imag == 0: return f"{amplitude.real:.1f}"
            if amplitude.real == 0: return f"{amplitude.imag:.1f}i"
            if amplitude.imag < 0: return f"{amplitude.real:.1f} - {abs(amplitude.imag):.1f}i"
            return f"{amplitude.real:.1f} + {amplitude.imag:.1f}i"
        return f"{amplitude:.1f}"