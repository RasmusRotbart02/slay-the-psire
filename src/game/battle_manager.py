"""This module contains the `BattleManager` class."""

from __future__ import annotations

from typing import TYPE_CHECKING

from src.quantum.quantum_state import QuantumState
from src.rendering import Color
if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.game.rooms.battle_room import BattleRoom



class BattleManager:
    """Manage the battle between the player and the enemies in battle rooms.

    At the end of the battle, the `reset` method should be called to go back to an "empty" state.
    """

    quantum_state: QuantumState | None
    enemies: list[Enemy]
    game_data: GameData

    battle_log: list[tuple[str, Color]]

    def __init__(self, game_data: GameData) -> None:
        """Initialize the battle manager.

        Args:
            game_data (GameData): The game data.
        """
        self.quantum_state = None
        self.enemies = []
        self.game_data = game_data
        self.battle_log = []

    def start_battle(self, battle_room: BattleRoom) -> None:
        """Start a battle in the given battle room.

        Args:
            battle_room (BattleRoom): The battle room.
        """
        self.enemies = [enemy.copy() for enemy in battle_room.enemies]
        self.quantum_state = QuantumState(len(self.enemies))
        # Initialize enemies in random state if they have the according attribute
        for i, enemy in enumerate(self.enemies):
            if hasattr(enemy, 'initial_state'):
                self.quantum_state.apply_gate_sequence(i, enemy.initial_state)
        self.battle_log.clear()
        self.log_action("Battle starts!")
        self.game_data.player_character.start_battle()
        self.start_turn()

    def reset(self) -> None:
        """Reset the battle manager to an "empty" state."""
        self.quantum_state = None
        self.enemies.clear()
        self.battle_log.clear()

    def use_card(self, card: Card, targets: list[Enemy]) -> None:
        """Use a card on the given targets.

        Args:
            card (Card): The card to use.
            targets (list[Enemy]): The targets to use the card on.
        """
        self.log_action(f"{self.game_data.player_character.name} uses {card.name}", color=Color.light_blue)
        self.game_data.player_character.current_discard_pile.append(card)
        self.game_data.player_character.current_hand.remove(card)
        self.game_data.player_character.current_energy -= card.cost
        card.use(targets, self.game_data)        

        self.refresh_enemy_entanglement_states()
        self.game_data.stats.cards_played += 1


    def kill_enemy(self, enemy: Enemy) -> None:
        """Kill the given enemy.

        Args:
            enemy (Enemy): The enemy to kill.
        """
        self.log_action(f"{enemy.name} was defeated!", color=Color.light_green)
        self.enemies.remove(enemy)
        self.refresh_enemy_entanglement_states()
        self.game_data.stats.enemies_defeated += 1

    def refresh_enemy_entanglement_states(self) -> None:
        """Refresh entanglement state for all remaining enemies."""
        for enemy in list(self.enemies):
            enemy.update_entanglement_state(self.game_data)
            if hasattr(enemy, "_select_attack_for_current_state"):
                enemy._select_attack_for_current_state()

    def start_turn(self) -> None:
        """Start a new turn."""
        for enemy in self.enemies:
            enemy.choose_next_attack()
        self.log_action("A new turn has started!")
        self.game_data.player_character.start_turn()

    def end_turn(self) -> None:
        """End the current turn."""
        self.game_data.player_character.end_turn()
        for enemy in self.enemies:
            enemy.use_attack(self.game_data)
        self.start_turn()

    def log_action(self, action: str, color: Color = Color.white) -> None:
        """Add an action to the battle log.

        The battle log is displayed in the corresponding block during the battle.
        It provides a record of the actions that have taken place.

        Args:
            action (str): The action to log.
        """
        self.battle_log.insert(0, (f"- {action}", color))

    def get_last_log_entries(self, num: int) -> list[tuple[str, Color]]:
        """Get the last `num` log entries.

        Args:
            num (int): The number of log entries to retrieve.

        Returns:
            list[str]: The last `num` log entries.
        """
        if num > len(self.battle_log):
            return self.battle_log
        return self.battle_log[-num:]
