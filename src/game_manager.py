"""This module provides the game manager which manages the game's scenes and non-battle-related logic."""

from __future__ import annotations

from typing import TYPE_CHECKING

from src.game.game_data import GameData, Difficulty
from src.game.players.ironket_character import IronketCharacter
from src.game.players.player_character import PlayerCharacter
from src.game.rooms.battle_room import BattleRoom
from src.rendering import Renderer
from src.scenes import scenes

if TYPE_CHECKING:
    from src.scenes import scene


class GameManager:
    """The game manager which manages the game's scenes and logic."""

    width: int
    height: int
    renderer: Renderer
    current_scene: scene.Scene
    game_data: GameData

    running: bool

    def __init__(self, width: int, height: int, debug: bool = True) -> None:
        """Initialize the game manager.

        Args:
            width (int): The width of the game on the terminal.
            height (int): The height of the game on the terminal.
            debug (bool, optional): Whether to enable debug mode. Defaults to True.
        """
        self.width = width
        self.height = height
        self.renderer = Renderer(width, height, debug)
        self.current_scene = scenes.SCENES["start"]
        self.running = True
        self.difficulty = Difficulty.NORMAL
        self.game_data = GameData(IronketCharacter(), self.difficulty)

    def draw(self) -> None:
        """Called whenever a new frame is to be drawn."""
        self.current_scene.draw(self.renderer)
        self.renderer.update()

    def start(self) -> None:
        """Start the game loop."""
        while self.running:
            self.draw()
            self.current_scene.update(self)

    def change_scene(self, scene_name: str) -> None:
        """Change the current scene.

        Args:
            scene_name (str): The name of the scene to change to.
        """
        self.current_scene.reset()
        self.current_scene = scenes.SCENES[scene_name]
        self.current_scene.activate(self)
        self.renderer.clear()

    def exit(self) -> None:
        """Exit the game.

        The game will (usually) end after the next user input.
        """
        self.running = False

    def next_room(self) -> None:
        """Move the player to the next room."""
        next_room = self.game_data.next_room()
        if next_room is None:
            self.change_scene("victory")
            return
        if isinstance(next_room, BattleRoom):
            self.game_data.battle_manager.start_battle(next_room)
        self.change_scene("room")


    def reset_game(self, player_character: PlayerCharacter) -> None:
        self.game_data = GameData(player_character, self.difficulty)
