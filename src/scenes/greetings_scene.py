"""This module specializes the "greetings" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.rendering import BoxStyle, Color

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.game.enemies.bosses.boss import Boss
    from src.rendering import Renderer

NEOW_CHARACTER = r"""
  __________...----..____..-'``-..___
,'                                   ```--.._
:    . .                                      ``._
|   . .                      -                    ``.
| . .               -.-      -.     -   -.           `.
:                     __           --            .     \
`._____________     (  `.   -.-      --  -   .   `     \
   `-----------------\   \_.--------..__..--.._ `. `.   :
                      `--'                     `-._ .   |
                                                   `.`  |
                                                     \` |
                                                      \ |
                                                      / \`.
                                                     /  _\-'
                                                    /_,'
"""  # credit: https://ascii.co.uk/art/whale

NEW_TEXT = """
Greetings!

I'm sending you to the top of this
quantum computer. Defeat the boss to
Slay the Ψre and save the world!

Play cards to use gates against opponents.
Measure them at the |1❭ state to defeat
them!

But the number of cards you can play
each round is limited by your energy.
Enemies will strike back, so be careful!
""".strip()


class GreetingsScene(scenes.Scene):
    """Specializes the "greetings" scene."""

    boss: Boss | None

    def __init__(self) -> None:
        """Initializes the "greetings" scene."""
        self.boss = None

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        self.boss = game_manager.game_data.boss

    @override
    def reset(self) -> None:
        pass

    @override
    def draw(self, renderer: Renderer) -> None:
        assert self.boss is not None, "Boss not initialized"
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_figure(20, 3, NEOW_CHARACTER)
        renderer.set_prompt("> [ENTER] to start! ")
        _draw_boss_info(self.boss, renderer)
        _draw_game_info(renderer)

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        input()
        game_manager.next_room()


def _draw_boss_info(boss: Boss, renderer: Renderer) -> None:
    """Render the boss information.

    Args:
        boss: The boss to render.
        renderer: The renderer to use.
    """
    width = 53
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
    renderer.draw_text(x + 2, y + 2, "Your Boss: ")
    renderer.draw_text(x + 2 + len("Your Boss: "), y + 2, boss.name, Color.red)
    renderer.draw_text_multiline(x + 2, y + 4, 27, boss.description)
    boss.render_icon(x + 32, y + 2, renderer)


def _draw_game_info(renderer: Renderer) -> None:
    """Render the game information.

    Args:
        renderer: The renderer to use.
    """
    width = 45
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
    for i, line in enumerate(NEW_TEXT.split("\n")):
        renderer.draw_text(x + 2, y + 2 + i, line)
