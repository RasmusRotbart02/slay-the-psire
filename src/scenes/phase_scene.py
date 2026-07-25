"""This module specializes the "greetings" scene for the Phase Walker character."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.game.game_data import GameData
from src.game.players.phasewalker_character import PhaseWalkerCharacter
from src.rendering import BoxStyle, Color

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.game.enemies.bosses.boss import Boss
    from src.rendering import Renderer

PHASE_INTERFEROMETER = r"""
       .---.          __......__
     / / ⚡ \ \      .-'          '-.
    | | 🧭  | |    /  [  Y-BASIS  ]  \
     \ \   / /    |    Circular Mode  |
   .---'---'---.  |                   |
  /   │ 𝜓(t) │  \  \    _..---.._    /
 |    ├───┬───┤   |  '-'         '-'
  \   │ ❪+❫ │   /    //    ||    \\
   '--┴───┴──'      //     ||     \\
     /|   |\       //      ||      \\
    /_|   |_\     [__]    [__]    [__]
"""

PHASE_WALKER_TEXT = """
Phase Alignment Complete!

Welcome, Phase Walker. You have been brought
online to manipulate the complex probability
planes of the system array.

Your instrumentation is tuned strictly to the
circular Y-basis.

Measure targets along the imaginary paths
|+i❭ and |-i❭ to collapse their waveforms into
complete thermal shutdown.

Mind your step across the coherence boundary, 
watch your energy, and walk the phase.
""".strip()


class PhaseWalkerGreetingsScene(scenes.Scene):
    """Specializes the "greetings" scene tailored for the Phase Walker."""

    boss: Boss | None

    def __init__(self) -> None:
        """Initializes the Phase Walker greetings scene."""
        self.boss = None

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        game_manager.game_data = GameData(PhaseWalkerCharacter(), game_manager.difficulty)
        self.boss = game_manager.game_data.boss

    @override
    def reset(self) -> None:
        pass

    @override
    def draw(self, renderer: Renderer) -> None:
        assert self.boss is not None, "Boss not initialized"
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)

        renderer.draw_figure(20, 1, PHASE_INTERFEROMETER, color=Color.light_blue)
        renderer.set_prompt("> [ENTER] to lock the phase phase! ")
        _draw_boss_info(self.boss, renderer)
        _draw_game_info(renderer)

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        input()
        game_manager.next_room()


def _draw_boss_info(boss: Boss, renderer: Renderer) -> None:
    """Render the target boss information matrix."""
    width = 50
    height = 10
    x = renderer.width - 4 - width
    y = renderer.height - height - 2
    renderer.draw_box(
        x,
        y,
        width,
        height,
        BoxStyle.double,
    )
    renderer.draw_text(x + 2, y + 2, "Target Signature: ")
    renderer.draw_text(x + 2 + len("Target Signature: "), y + 2, boss.name, Color.red)
    renderer.draw_text_multiline(x + 2, y + 4, 27, boss.description)
    boss.render_icon(x + 32, y + 2, renderer)


def _draw_game_info(renderer: Renderer) -> None:
    """Render the specialized phase manipulation manual text."""
    width = 46
    height = 17
    x = 3
    y = 12
    renderer.draw_box(
        x,
        y,
        width,
        height,
        BoxStyle.double,
    )
    for i, line in enumerate(PHASE_WALKER_TEXT.split("\n")):
        renderer.draw_text(x + 2, y + 2 + i, line)