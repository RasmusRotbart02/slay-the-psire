"""This module specializes the "start" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.rendering import BoxStyle, Color, TextAlign
from src.game.players.ironket_character import IronketCharacter
from src.game.players.observer_character import ObserverCharacter  
from src.game.players.phasewalker_character import PhaseWalkerCharacter  
from src.game_manager import Difficulty

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.rendering import Renderer

TOWER_CHARACTER_1 = r"""
             .. - ----.
             I'__. ..- '';"""

TOWER_CHARACTER_2 = r"""
             |           .
             J.
              L:..._.- -' .
              |.
              J:.
               L::. ..- -' ."""

TOWER_CHARACTER_3 = r"""
               |.
               J::.
                LP::_..- -' .
                |:."""

TOWER_CHARACTER_4 = r"""
________________J88:.         _________________"""

TOWER_CHARACTER_5 = r"""
     ##########. LPP::..- -' .
     `"###########:.       .
      `"#########:.    _J
            "PPPPPPP                           """  # credit: https://ascii.co.uk/art/pisa


class StartScene(scenes.Scene):
    """Specializes the "start" scene."""

    invalid_selection: str | None

    def __init__(self) -> None:
        """Initialize the "start" scene."""
        self.invalid_selection = None
        self.current_difficulty = "NORMAL"

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        self.current_difficulty = game_manager.difficulty.name

    @override
    def reset(self) -> None:
        self.invalid_selection = None

    @override
    def draw(self, renderer: Renderer) -> None:
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_text(
            renderer.width // 2,
            2,
            "Welcome to Slay the Ψre!",
            text_align=TextAlign.center,
        )
        renderer.draw_text(
            5,
            8,
            "[1] Start Game as The Ironket",
        )
        renderer.draw_text(
            5,
            9,
            "[2] Start Game as The Observer",
        )
        renderer.draw_text(
            5,
            10,
            "[3] Start Game as The Phase Walker",
        )
        renderer.draw_text(
            5,
            11,
            "[4] Difficulty",
        )
        renderer.draw_text(
            5,
            12,
            "[5] How to Play",
        )
        renderer.draw_text(
            5,
            13,
            "[6] Credits",
        )
        renderer.draw_text(
            5,
            15,
            "[X] Exit",
        )
        renderer.set_prompt(
            "> Action: ",
            [f">> Invalid Selection: {self.invalid_selection}"] if self.invalid_selection is not None else [],
            [Color.red],
        )

        spire_y = 12
        renderer.draw_figure(50, spire_y, TOWER_CHARACTER_1, color=Color.red)
        renderer.draw_figure(50, spire_y + 2, TOWER_CHARACTER_2, color=Color.yellow)
        renderer.draw_figure(50, spire_y + 8, TOWER_CHARACTER_3, color=Color.light_yellow)
        renderer.draw_figure(50, spire_y + 11, TOWER_CHARACTER_4, color=Color.white)
        renderer.draw_figure(50, spire_y + 12, TOWER_CHARACTER_5, color=Color.dark_gray)

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        selection = input().lower()
        if selection == "1":
            game_manager.reset_game(IronketCharacter())
            game_manager.change_scene("greetings")
        elif selection == "2":
            game_manager.reset_game(ObserverCharacter())
            game_manager.change_scene("observer")
        elif selection == "3":
            game_manager.reset_game(PhaseWalkerCharacter())
            game_manager.change_scene("phase")
        elif selection == "4":
            game_manager.change_scene("difficulty")
        elif selection == "5":
            game_manager.change_scene("how_to")
        elif selection == "6":
            game_manager.change_scene("credits")
        elif selection == "x":
            game_manager.exit()
        else:
            self.invalid_selection = selection
