"""This module specializes the "card_reward" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.game.cards.card import Card
from src.rendering import BoxStyle, Color, TextAlign

if TYPE_CHECKING:
    import src.game_manager as manager
    from src.rendering import Renderer


class CardRewardScene(scenes.Scene):
    """Specializes the "card_reward" scene."""

    selection_error: str = ""
    rewards: list[Card]

    def __init__(self) -> None:
        """Initialize the CardRewardScene."""
        self.selection_error = ""
        self.rewards = []

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        self.rewards = game_manager.game_data.get_card_reward()

    @override
    def reset(self) -> None:
        self.selection_error = ""
        self.rewards.clear()

    @override
    def draw(self, renderer: Renderer) -> None:
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_text(renderer.width // 2, 8, "Choose a card to add to your deck!", text_align=TextAlign.center)

        card_size = Card.get_rendered_size()

        for i, card in enumerate(self.rewards):
            renderer.draw_text(
                renderer.width // 2 + (i - 1) * (card_size[0] + 5), 12, f"[CARD {i + 1}]", text_align=TextAlign.center
            )
            card.render(renderer.width // 2 - card_size[0] // 2 + (i - 1) * (card_size[0] + 5), 13, renderer)

        y_bottom = 13 + card_size[1] + 2

        renderer.draw_text(renderer.width // 2, y_bottom, "X - Skip reward", text_align=TextAlign.center)

        renderer.set_prompt("> Choose a reward: ", [self.selection_error], [Color.red])

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        selection = input()
        player_deck = game_manager.game_data.player_character.full_deck.cards
        if selection in {"1", "2", "3"}:
            index = int(selection) - 1
            player_deck.append(self.rewards[index])
        elif selection != "X":
            self.selection_error = "Please choose a valid option."
            return
        game_manager.next_room()
