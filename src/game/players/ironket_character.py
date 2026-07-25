"""This module implements the 'Ironket' character."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.cards.deck import Deck
from src.game.cards.specific_cards.bloch import BlochCard
from src.game.cards.specific_cards.cx_gate import CXGateCard
from src.game.cards.specific_cards.measure import MeasureCard
from src.game.cards.specific_cards.sx_gate import SXGateCard
from src.game.cards.specific_cards import h_gate, z_gate, x_gate
from src.game.players.player_character import PlayerCharacter

if TYPE_CHECKING:
    from src.rendering import Renderer

IRONKET_STRING = """
╲│φ❭╱
 ╲│╱
  ╳
 ╱ ╲
╱   ╲
""".strip("\n")


class IronketCharacter(PlayerCharacter):
    """Represents 'The Ironket', a playable character."""

    def __init__(self) -> None:
        """Initialize the `IronketCharacter`."""
        super().__init__(0, "The Ironket", 60)

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        renderer.draw_figure(x, y, IRONKET_STRING)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        return 5, 5

    @override
    def get_starting_deck(self) -> Deck:
        deck1 = Deck(
            [BlochCard() for _ in range(3)]
            + [MeasureCard() for _ in range(10)]
            + [SXGateCard() for _ in range(10)]
            + [CXGateCard() for _ in range(1)]
        )

        deck2 = Deck(
            [BlochCard()   for _ in range(2)]  
            + [MeasureCard() for _ in range(3)]  
            + [SXGateCard()  for _ in range(3)]  
            + [h_gate.HGateCard()   for _ in range(2)]  
            + [z_gate.ZGateCard()   for _ in range(1)]  
            + [x_gate.XGateCard()   for _ in range(1)]  

        )
        
        return deck2
        
