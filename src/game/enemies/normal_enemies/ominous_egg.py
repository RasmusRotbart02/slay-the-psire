"""This module implements the 'Ominous Egg' enemy."""

from __future__ import annotations

from typing import TYPE_CHECKING, override
import random

from src.game.enemies.attacks.normal_attack import NormalAttack
from src.game.enemies.attacks.superposition_attack import SuperpositionAttack
from src.game.enemies.attacks.fidelity_attack import FidelityAttack
from src.game.enemies.attacks.noise_attack import NoiseAttack
from src.game.enemies.enemy import Enemy
from src.quantum.gates import InitialState
from src.rendering import Color

if TYPE_CHECKING:
    from src.rendering import Renderer
    from src.game.game_data import GameData



EGG_STAGE0_TEXT = r"""

    ,'"`.
   /     \
  :       :
  :       :
   `.___,'  

""".rstrip("\n")   # Credit: https://asciiart.website/art/4712

EGG_STAGE1_TEXT = r"""

    ,'"`.
   /╲/   \
  :  ╲__  :
  :   |   :
   `.___,'  

""".rstrip("\n")   # Credit: https://asciiart.website/art/4712


EGG_HATCHED_TEXT = r"""
            __
           / _)
    .-^^^-/ /
 __/       /
<__.|_|-|_|

""".strip("\n")  # Credit: https://asciiart.website/art/642



class OminousEggEnemy(Enemy):
    """'Ominous-Egg' is a normal enemy that deals little damage and gradually hatches. 
        Ones hatched it deals massive damage."""

    def __init__(self) -> None:
        """Initialize the 'Ominous Egg' enemy."""
        # self.initial_state = random.choice([
        #     InitialState.ZERO,
        #     InitialState.PLUS,
        # ])

        self.turn_count = 0
        self.noise_attack = NoiseAttack()
        super().__init__(
            "Ominous Egg",
            [
                FidelityAttack(0.2),
                NormalAttack(15),
            ],
        )

    @override
    def render(self, x: int, y: int, renderer: Renderer) -> None:
        if self.turn_count == 1:
            renderer.draw_figure(x, y, EGG_STAGE0_TEXT, color=Color.white)
        elif self.turn_count == 2:
            renderer.draw_figure(x, y, EGG_STAGE1_TEXT, color=Color.white)
        else:
            renderer.draw_figure(x, y, EGG_HATCHED_TEXT, color= Color.yellow)

    @override
    def get_rendered_size(self) -> tuple[int, int]:
        if self.turn_count < 3:
            return 10, 5
        return 16, 5

    @override
    def copy(self) -> Enemy:
        return OminousEggEnemy()
    
    @override
    def choose_next_attack(self, attack_index = -1):
        """Choose different attack based on stage of egg."""
        self.turn_count += 1
        if self.turn_count == 1 or self.turn_count == 2:
            self.intended_attack = self.possible_attacks[0]
        # After 2 turns where egg was not defeated
        # a dino hatches which deals significat damage
        else:
            self.name = "Schrödino"
            self.intended_attack = self.possible_attacks[1]
        
        return self.intended_attack
    
    @override
    def use_attack(self, game_data: GameData) -> None:
        """Add message to battle log, once egg has hatched."""
        if self.turn_count == 3:
            game_data.battle_manager.log_action("The Ominous Egg hatches... Schroedino appears!")
        super().use_attack(game_data)
        if self.turn_count < 3:
            self.noise_attack.use(self, game_data)