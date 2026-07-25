"""This module contains the `BattleRoom` class."""

from __future__ import annotations

from typing import TYPE_CHECKING, override
import textwrap

from src.game.rooms.room import Room
from src.rendering import BoxStyle, Color, TextAlign

if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.enemies.enemy import Enemy
    from src.game.game_data import GameData
    from src.rendering import Renderer

HP_FULL = "█"
HP_EMPTY = "░"
HP_BAR_SIZE = 17
BATTLE_LOG_WIDTH = 30 # originally 15 new: 24


class BattleRoom(Room):
    """A room where the player battles enemies (normal enemies or bosses)."""

    enemies: list[Enemy]

    last_error: str
    playing_card: Card | None
    selected_enemies: list[Enemy]

    def __init__(self, name: str, enemies: list[Enemy]) -> None:
        """Initialize a BattleRoom instance.

        Args:
            name (str): The name of the room.
            enemies (list[Enemy]): The list of enemies in the room.
        """
        super().__init__(name)
        self.enemies = enemies
        self.last_error = ""
        self.playing_card = None
        self.selected_enemies = []

    @override
    def select(self, selection: str, game_data: GameData) -> None:
        if self.playing_card is None and selection.lower() == "x":
            game_data.battle_manager.end_turn()
            return
        try:
            selected_index = int(selection) - 1
        except ValueError:
            self.last_error = "Invalid selection"
            return
        if self.playing_card is None:
            self.select_card(selected_index, game_data)
        else:
            self.select_enemy(selected_index, game_data)

    def select_card(self, card_index: int, game_data: GameData) -> None:
        """Apply the `select` logic to pick a card from the player's hand.

        Args:
            card_index (int): The index of the card to select.
            game_data (GameData): The game data.
        """
        if card_index < 0 or card_index >= len(game_data.player_character.current_hand):
            self.last_error = "Invalid card index - Select a card from your hand"
            return
        if game_data.player_character.current_hand[card_index].get_num_targets() > len(game_data.battle_manager.enemies):
            self.last_error = "Can NOT play that card! Too little enemies!"
            return
        card = game_data.player_character.current_hand[card_index]
        if game_data.player_character.current_energy < card.cost:
            self.last_error = "Not enough energy"
            return
        if card.get_num_targets() == 0:
            game_data.battle_manager.use_card(card, [])
        else:
            self.playing_card = card
        self.last_error = ""

    def select_enemy(self, enemy_index: int, game_data: GameData) -> None:
        """Apply the `select` logic to pick an enemy from the battle manager's list of enemies.

        Args:
            enemy_index (int): The index of the enemy to select.
            game_data (GameData): The game data.
        """
        assert self.playing_card is not None, "No card selected"
        room = game_data.current_room()
        assert isinstance(room, BattleRoom), "Expected BattleRoom"
        if enemy_index < 0 or enemy_index >= len(game_data.battle_manager.enemies):
            self.last_error = "Invalid enemy index - Select an enemy from the list"
            return
        selected_enemy = game_data.battle_manager.enemies[enemy_index]
        if selected_enemy in self.selected_enemies:
            self.last_error = "Enemy already selected"
            return
        self.selected_enemies.append(selected_enemy)
        if len(self.selected_enemies) == self.playing_card.get_num_targets():
            game_data.battle_manager.use_card(self.playing_card, self.selected_enemies)
            self.playing_card = None
            self.selected_enemies.clear()
        self.last_error = ""

    @override
    def render(self, game_data: GameData, renderer: Renderer) -> None:
        y_end_1 = _render_player(game_data, renderer)
        y_end_2 = _render_enemies(game_data, renderer)
        y_end = max(y_end_1, y_end_2)

        renderer.draw_line(1, y_end + 1, renderer.width - 2 - BATTLE_LOG_WIDTH, y_end + 1, BoxStyle.thick)

        _render_hand(y_end + 2, game_data, renderer)

        if self.playing_card is None:
            prompt_text = "> Select Card: "
        elif len(self.selected_enemies) < self.playing_card.get_num_targets():
            prompt_text = (
                f"> Select target {len(self.selected_enemies) + 1}: "
                if self.playing_card.get_num_targets() != 1
                else "> Select target: "
            )
        else:
            msg = "Unexpected state"
            raise AssertionError(msg)

        renderer.set_prompt(
            prompt_text,
            [self.last_error] if self.last_error else [],
            [Color.red] if self.last_error else [],
        )

        _render_battle_log(game_data, renderer)

    @override
    def copy(self) -> BattleRoom:
        return BattleRoom(self.name, [enemy.copy() for enemy in self.enemies])


def _render_battle_log(game_data: GameData, renderer: Renderer) -> None:
    """Render the battle log.

    Args:
        game_data (GameData): The game data.
        renderer (Renderer): The renderer.
    """
    y_start = 6
    x_start = renderer.width - BATTLE_LOG_WIDTH - 1
    renderer.draw_line(x_start, y_start, x_start, renderer.height - 2, BoxStyle.thick)
    renderer.draw_text(x_start + 1, y_start, "Battle Log")
    available_text_width = BATTLE_LOG_WIDTH - 2
    num_lines = renderer.height - 1 - y_start
    log_entries = game_data.battle_manager.get_last_log_entries(num_lines)
    current_y = y_start + 1
    for entry, color in log_entries:
        # if current_y >= renderer.height - 1:
        #     break
        wrapped_lines = textwrap.wrap(
            entry, 
            width=available_text_width, 
            subsequent_indent="  " 
        )
        
        for line in wrapped_lines:
            if current_y > renderer.height - 3:
                break
            renderer.draw_text(x_start + 1, current_y, line, color=color)
            current_y += 1


def _render_enemies(game_data: GameData, renderer: Renderer) -> int:
    """Render the enemies in the battle room.

    Args:
        game_data (GameData): The game data.
        renderer (Renderer): The renderer.

    Returns:
        int: The y-coordinate of the line below the enemies.
    """
    room = game_data.current_room()
    assert isinstance(room, BattleRoom), f"Expected BattleRoom, got {type(room)}"
    assert game_data.battle_manager.quantum_state is not None, "Quantum state is None"
    enemies = game_data.battle_manager.enemies
    y_start = 7
    max_height = max(x.get_rendered_size()[1] for x in enemies) if enemies else 0
    current_x = 35 # previously 40

    for i, enemy in enumerate(enemies):
        size = enemy.get_rendered_size()
        title_text = f"[{i + 1}] - {enemy.name}"
        max_width = max(size[0], len(title_text))
        # Title
        renderer.draw_text(
            current_x + max_width // 2,
            y_start,
            title_text,
            text_align=TextAlign.center,
        )
        # Intended Attack
        assert enemy.intended_attack is not None, "Enemy has no intended attack"
        enemy.intended_attack.render(current_x + max_width // 2, y_start + 1, renderer) # x = current_x+max_width+2
        # Enemy
        enemy.render(
            current_x + max_width // 2 - size[0] // 2,
            y_start + 3 + max_height - size[1],
            renderer,
        )
        current_x += max_width + 5 # previously 3

    center_x = (current_x - 3 + 40) // 2
    bottom_y = y_start + max_height + 3
    game_data.battle_manager.quantum_state.render(center_x, bottom_y + 1, renderer)
    return y_start + max_height + 4


def _render_hand(y: int, game_data: GameData, renderer: Renderer) -> None:
    """Render the player's hand.

    Args:
        y (int): The y-coordinate of the hand.
        game_data (GameData): The game data.
        renderer (Renderer): The renderer.
    """
    player = game_data.player_character
    hand = player.current_hand

    for i, card in enumerate(hand):
        renderer.draw_text(2 + 14 * i + 6, y, f"[CARD {i + 1}]", text_align=TextAlign.center)
        card.render(2 + 14 * i, y + 1, renderer)
    end_x = 2 + 14 * 5
    renderer.draw_box(end_x, y + 6, 15, 2, BoxStyle.single)
    renderer.draw_text(end_x + 8, y + 7, "X - End Turn", text_align=TextAlign.center)
    renderer.draw_box(end_x + 4, y + 3, 6, 2, BoxStyle.double)
    renderer.draw_text(
        end_x + 7,
        y + 4,
        f"{player.current_energy}/{player.max_energy}",
        text_align=TextAlign.center,
    )
    renderer.draw_text(
        end_x + 8,
        y + 2,
        "Energy",
        text_align=TextAlign.center,
    )


def _render_player(game_data: GameData, renderer: Renderer) -> int:
    """Render the player's information.

    Args:
        game_data (GameData): The game data.
        renderer (Renderer): The renderer.

    Returns:
        int: The y-coordinate of the line below the player's information.
    """
    player = game_data.player_character
    y_start = 7

    # Character
    player_name = f"[{player.name}]"
    character_size = player.get_rendered_size()
    max_size = max(character_size[0], len(player_name))
    renderer.draw_text(5 + max_size // 2, y_start, player_name, text_align=TextAlign.center)
    player.render(5 + max_size // 2 - character_size[0] // 2, y_start + 2, renderer)
    # Stats
    hp_text = f"HP: │{player.current_health}❭ / │{player.max_health}❭"
    renderer.draw_text(
        5 + max_size // 2,
        y_start + 4 + character_size[1],
        hp_text,
        text_align=TextAlign.center,
    )

    full_ratio = player.current_health / player.max_health
    full_bar = HP_FULL * int(full_ratio * HP_BAR_SIZE)
    empty_bar = HP_EMPTY * int(HP_BAR_SIZE - full_ratio * HP_BAR_SIZE)
    hp_bar = full_bar + empty_bar
    renderer.draw_text(
        5 + max_size // 2,
        y_start + 5 + character_size[1],
        hp_bar,
        text_align=TextAlign.center,
    )
    renderer.draw_text(
        4 + len(hp_bar),
        y_start + 5 + character_size[1],
        f"(⛨:{player.current_block})",
    )
    
    # Fidelity
    fidelity_percent = int(player.fidelity * 100)
    fidelity_text = f"Fidelity: {fidelity_percent}%"
    renderer.draw_text(
        5 + max_size // 2,
        y_start + 7 + character_size[1],
        fidelity_text,
        text_align=TextAlign.center,
    )
    return y_start + 7 + character_size[1]
