"""This module contains the `GameData` class."""

from __future__ import annotations

from typing import TYPE_CHECKING
from dataclasses import dataclass

from src.game import registry
from src.game.battle_manager import BattleManager
from src.game.rooms.battle_room import BattleRoom

if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.enemies.bosses.boss import Boss
    from src.game.players.player_character import PlayerCharacter
    from src.game.rooms.room import Room

BOSS_ROOM = 8

@dataclass
class RunStatistics:
    """Track statistics for current run."""
    cards_played: int = 0
    enemies_defeated: int = 0


class GameData:
    """Represents information about the game state."""

    boss: Boss
    player_character: PlayerCharacter
    battle_manager: BattleManager

    room_index: int
    rooms: list[Room]

    def __init__(self, player_character: PlayerCharacter) -> None:
        """Initialize a new game data instance.

        Args:
            player_character (PlayerCharacter): The player character.
        """
        self.room_index = 0
        self.player_character = player_character
        self.rooms = []
        self.battle_manager = BattleManager(self)
        self.boss = registry.get_random_boss()
        self.stats = RunStatistics()

    def next_room(self) -> Room | None:
        """Move to the next room.

        Returns:
            Room | None: The new room or None if the game is over.
        """
        self.room_index += 1
        if self.room_index == BOSS_ROOM:
            new_room = BattleRoom(f"Boss Fight: {self.boss.name}", [self.boss])
        elif self.room_index > BOSS_ROOM:
            return None
        else:
            new_room = registry.get_random_room()
        self.rooms.append(new_room)
        return new_room

    def current_room(self) -> Room:
        """Get the current room.

        Returns:
            Room: The current room.
        """
        return self.rooms[self.room_index - 1]

    def get_card_reward(self) -> list[Card]:  # noqa: PLR6301
        """Get the card reward for the current room.

        This is an instance method because it may be changed to depend on the current floor.

        Returns:
            list[Card]: The card reward, consisting of three cards.
        """
        return registry.get_random_card_rewards()
