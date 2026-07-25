"""This module implements the 'Twisted Vines' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from src.game.enemies.attacks.attack import Attack
from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack
from src.game.enemies.attacks.entangle_attack import EntangleAttack
from src.game.enemies.enemy import Enemy
from src.rendering import Color

if TYPE_CHECKING:
    from src.rendering import Renderer
    from src.game.game_data import GameData

VINES_SINGLE1 = r"""
    /\
   / / >
 < \ \
   / / >
  <\ \>  
   /_/        
""".strip("\n")  # Credit: https://gemini.google.com

VINES_SINGLE2 = r"""
         ____ 
       -/ ___\>
     __/ / 
   </ __/>     
   /_/-     
""".strip("\n") # Credit: Me

VINES_ENTANGLED = r"""
                @
        @      ╱╱>       
       <╲╲___╱╱          
         \––@╲╲ 
           ╱╱ ╲╲>
""".strip("\n") # Credit: Me

class TwistedVinesEnemy(Enemy):
    """'Twisted-Vines' that has a chance to entangle its state and become more powerful."""
    
    def __init__(self, is_primary:bool) -> None:
        """Initialize the 'Twisted-Vines' enemy."""
        self.is_entangled = False
        self.is_primary = is_primary
        self.turn_count = 0  
        
        if is_primary:
            attacks = [
                EntangleAttack(),
                NormalAttack(3),       # weak before entangle
                NormalAttack(6),       # strong after entangle
            ]
        else:
            attacks = [
                NormalAttack(2),       # weak before entangle
                NormalAttack(5),       # strong after entangle
            ]
        
        super().__init__("Twisted Vine", attacks)

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        if self.is_entangled and not self.is_primary:
            return
        elif self.is_entangled and self.is_primary:
            renderer.draw_figure(x + 5, y, VINES_ENTANGLED, color=Color.green)
        elif not self.is_entangled and self.is_primary:
            renderer.draw_figure(x, y, VINES_SINGLE1, color=Color.green)
        else:
            renderer.draw_figure(x, y, VINES_SINGLE2, color=Color.green)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        if self.is_primary and self.is_entangled:
            return 11, 5
        elif self.is_primary and not self.is_entangled:
            return 8, 6
        elif not self.is_primary and not self.is_entangled: 
            return 12, 5
        else:
            return 0,0
    @override
    def copy(self) -> Enemy:
        return TwistedVinesEnemy(self.is_primary)
    

    def _select_attack_for_current_state(self) -> None:
        """Choose the appropriate attack based on the current entanglement state."""
        
        # Avoid overriding initial entangle attack after player uses card
        # -> update_entanglement
        if self.is_primary and self.turn_count == 1:
            return

        if self.is_primary:
            if self.is_entangled:
                self.intended_attack = self.possible_attacks[2]
            else:
                self.intended_attack = self.possible_attacks[1]
        else:
            if self.is_entangled:
                self.intended_attack = self.possible_attacks[1]
            else:
                self.intended_attack = self.possible_attacks[0]

    @override
    def choose_next_attack(self, attack_index: int = -1) -> Attack:
        self.turn_count += 1
        if self.is_primary and self.turn_count == 1:
            self.intended_attack = self.possible_attacks[0]  # Entangle if not yet entangled
        else:
            self._select_attack_for_current_state()

        return self.intended_attack
    
    @override
    def use_attack(self, game_data: GameData) -> None:
        super().use_attack(game_data)
        self.update_entanglement_state(game_data)

    @override
    def update_entanglement_state(self, game_data: GameData) -> None:
        """Checks current entanglement state and updates the entanglement status."""
        if game_data.battle_manager.quantum_state is None:
            self.is_entangled = False
            return

        partitions = game_data.battle_manager.quantum_state._get_separable_partitions()
        if self not in game_data.battle_manager.enemies:
            self.is_entangled = False
            return

        my_idx = game_data.battle_manager.enemies.index(self)
        self.is_entangled = any(my_idx in p and len(p) > 1 for p in partitions)



