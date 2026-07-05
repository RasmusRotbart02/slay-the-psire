"""This module implements the 'Phase Walker' player character class."""

from __future__ import annotations

from typing import TYPE_CHECKING, override
from src.game.cards.deck import Deck
from src.game.cards.specific_cards.bloch import BlochCard
from src.game.cards.specific_cards.cx_gate import CXGateCard
from src.game.cards.specific_cards.measurey import MeasureYCard
from src.game.cards.specific_cards.sx_gate import SXGateCard
from src.game.players.player_character import PlayerCharacter
from src.rendering import Color

if TYPE_CHECKING:
    from src.rendering import Renderer

PHASE_WALKER_SPRITE = """
 (⚡🧭)
.─┴𝜓┴─.
│❪+❫│
'─┬─'
 / \
""".strip("\n")


class PhaseWalkerCharacter(PlayerCharacter):
    """The Phase Walker performs measurements strictly in the Y-basis."""

    basis_shifted: bool

    def __init__(self, name: str = "The Phase Walker") -> None:
        """Initialize the Phase Walker character with custom quantum stats."""
        super().__init__(
            name=name,
            max_health=75,
            character_id=2,
        )
        self.basis_shifted = False

    def toggle_y_basis(self) -> str:
        """Toggles the combat perspective into the circular Y-basis."""
        self.basis_shifted = not self.basis_shifted
        if self.basis_shifted:
            return "Rotated state vector by S_DAGGER and H-Gate. Currently evaluating in the Y-basis (|+i) / |-i)⟩."
        return "Collapsed back to the computational Z-basis (|0) / |1)⟩."

    @override
    def take_damage(self, amount: int) -> None:
        """Overridden damage hook to showcase an Y-basis passive mitigation."""
        final_damage = amount
        if self.basis_shifted:
            final_damage = max(1, int(amount * 0.707))

        super().take_damage(final_damage)

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        """Renders the character sprite during battle loops."""
        color = Color.light_magenta if self.basis_shifted else Color.light_blue
        renderer.draw_figure(x, y, PHASE_WALKER_SPRITE, color=color)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        """Returns the width and height dimensions of the character's ASCII sprite."""
        return 9, 5

    @override
    def get_starting_deck(self) -> Deck:
        """Returns the list of starting cards for the Phase Walker."""
        return Deck(
            [BlochCard() for _ in range(3)]
            + [MeasureYCard() for _ in range(10)]
            + [SXGateCard() for _ in range(10)]
            + [CXGateCard() for _ in range(1)]
        )