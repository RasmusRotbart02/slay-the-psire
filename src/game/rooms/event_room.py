"""This module contains the `EventRoom` class."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.rooms.room import Room

if TYPE_CHECKING:
    from src.game.events.event import Event
    from src.game.game_data import GameData
    from src.rendering import Renderer


class EventRoom(Room):
    """A room where an event happens."""

    event: Event

    def __init__(self, event: Event) -> None:
        """Initialize the event room.

        Args:
            event (Event): The event that happens in the room.
        """
        super().__init__(event.name)
        self.event = event

    @override
    def render(self, game_data: GameData, renderer: Renderer) -> None:
        self.event.render(renderer)

    @override
    def select(self, selection: str, game_data: GameData) -> None:
        self.event.select(selection, game_data)

    @override
    def copy(self) -> EventRoom:
        return EventRoom(self.event.copy())
