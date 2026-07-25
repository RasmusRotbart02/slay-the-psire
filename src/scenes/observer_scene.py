"""This module specializes the "greetings" scene for the Observer character."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.game.game_data import GameData
from src.game.players.observer_character import ObserverCharacter
from src.rendering import BoxStyle, Color

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.game.enemies.bosses.boss import Boss
    from src.rendering import Renderer

OBSERVER_APPARATUS = r"""
       .---.           _......_
      /  .  \      _.-'        '-._
     |\  |  /|   .'  [  X-BASIS  ]  '.
     | '---' |  /    Active Mode      \
  ___|_______|___|                    |
 [_______________]   .--.      .--.   |
     |   |   |       |  |      |  |   /
     |   |   |       '--'      '--' .'
     [___|___]        '--......--' -'
"""

OBSERVER_TEXT = """
Calibration Complete!

Welcome, Operator. You have been tasked with
stabilizing this crumbling quantum array. 

Unlike ordinary nodes, your instrumentation is
tuned to the X-basis. Use your H-Gates to
rotate reality itself!

Measure your targets along the diagonal axis
|+❭ and |-❭ to collapse their vectors and
neutralize their threat cores.

Watch your thermal energy overhead, step into
the field, and observe carefully.
""".strip()


class ObserverGreetingsScene(scenes.Scene):
    """Specializes the "greetings" scene tailored for the Observer."""

    boss: Boss | None

    def __init__(self) -> None:
        """Initializes the Observer greetings scene."""
        self.boss = None

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        game_manager.game_data = GameData(ObserverCharacter(), game_manager.difficulty)
        self.boss = game_manager.game_data.boss

    @override
    def reset(self) -> None:
        pass

    @override
    def draw(self, renderer: Renderer) -> None:
        assert self.boss is not None, "Boss not initialized"
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)

        # Uses standard safe existing color 'light_blue' to prevent crashes
        renderer.draw_figure(20, 2, OBSERVER_APPARATUS, color=Color.light_blue)
        renderer.set_prompt("> [ENTER] to open the shutter! ")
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
    """Render the specialized quantum manual text."""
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
    for i, line in enumerate(OBSERVER_TEXT.split("\n")):
        renderer.draw_text(x + 2, y + 2 + i, line)