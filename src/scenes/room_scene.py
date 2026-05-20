"""This module specializes the "room" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.game.rooms.battle_room import BattleRoom
from src.game.rooms.event_room import EventRoom
from src.rendering import BoxStyle

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.game.game_data import GameData
    from src.game.rooms.room import Room
    from src.rendering import Renderer


class RoomScene(scenes.Scene):
    """Specializes the "room" scene."""

    room: Room | None
    game_data: GameData | None
    room_index: int

    def __init__(self) -> None:
        """Initialize the "room" scene."""
        self.room = None
        self.game_data = None
        self.room_index = 0

    @override
    def reset(self) -> None:
        self.room = None

    def set_room(self, room: Room) -> None:
        """Set the room for the RoomScene."""
        self.room = room

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        self.room_index = game_manager.game_data.room_index
        self.room = game_manager.game_data.current_room()
        self.game_data = game_manager.game_data

    @override
    def draw(self, renderer: Renderer) -> None:
        assert self.room is not None, "RoomScene.draw() called before room is set"
        assert self.game_data is not None, "RoomScene.draw() called before game_data is set"

        renderer.clear()

        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_box(2, 2, renderer.width - 5, 2, BoxStyle.double)
        renderer.draw_text(4, 3, f"Floor {self.room_index}: {self.room.name}")
        self.room.render(self.game_data, renderer)

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        assert self.room is not None, "RoomScene.update() called before room is set"

        selection = input()
        self.room.select(selection, game_manager.game_data)

        if game_manager.game_data.player_character.current_health <= 0:
            game_manager.game_data.battle_manager.reset()
            game_manager.change_scene("game_over")  # TODO
            return
        if isinstance(self.room, BattleRoom) and not game_manager.game_data.battle_manager.enemies:
            game_manager.game_data.battle_manager.reset()
            game_manager.change_scene("card_reward")
            return
        if isinstance(self.room, EventRoom) and self.room.event.next_scene:
            next_scene = self.room.event.next_scene
            if next_scene == "room":
                game_manager.next_room()
            else:
                game_manager.change_scene(next_scene)
