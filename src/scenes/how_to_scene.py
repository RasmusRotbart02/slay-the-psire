"""This module specializes the "how_to" scene."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

import src.scenes.scene as scenes
from src.game import registry
from src.game.enemies.normal_enemies import x_spider, z_spider, qubling
from src.rendering import BoxStyle, Color, TextAlign

if TYPE_CHECKING:
    from collections.abc import Callable

    import src.game_manager as manager
    from src.rendering import Renderer


class HowToScene(scenes.Scene):
    """Specializes the "how_to" scene."""

    page: int
    titles: list[str]
    pages: list[Callable[[Renderer], None]]

    def __init__(self) -> None:
        """Initializes a new instance of the HowToScene class."""
        super().__init__()
        self.page = 0
        self.titles = [
            "How to Play",
            "Battles - Playing Cards",
            "Battles - Enemies (1)",
            "Battles - Enemies (2)",
            "Battles - Enemies (3)",
            "Battles - Enemies (4)",
            "Rewards",
            "Rooms",
            "Bosses",
            "Ending a Run",
        ]
        self.pages = [
            draw_page_1,
            draw_page_2,
            draw_page_3,
            draw_page_4,
            draw_page_5,
            draw_page_5_2,
            draw_page_6,
            draw_page_7,
            draw_page_8,
            draw_page_9,
        ]

    @override
    def activate(self, game_manager: manager.GameManager) -> None:
        pass

    @override
    def reset(self) -> None:
        self.page = 0

    @override
    def draw(self, renderer: Renderer) -> None:
        renderer.clear()
        renderer.draw_box(0, 0, renderer.width - 1, renderer.height - 1, BoxStyle.full)
        renderer.draw_text(renderer.width // 2, 4, self.titles[self.page], text_align=TextAlign.center)

        self.pages[self.page](renderer)
        renderer.set_prompt("> [ENTER] for next page ")

    @override
    def update(self, game_manager: manager.GameManager) -> None:
        input()
        if self.page < len(self.pages) - 1:
            self.page += 1
        else:
            game_manager.change_scene("start")


def draw_page_1(renderer: Renderer) -> None:
    """Draws the first page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
"Slay the Ψsire" is a Roguelike, turn-based deck-building game.

Roguelike: Players explore a procedurally generated set of rooms and fights. During each "run", they continuously grow in power, but deaths are permanent and require the player to start a new run.

Deck-building: Players use a deck of cards to battle. Throughout the run, they add cards to their deck to gain new abilities and strategies.

Each Slay the Ψre run consists of a series of "Rooms" and ends with a boss fight.
A room can be randomly chosen from a pool of available battles against monsters that yield new cards when defeated, or events where the player can choose an action and gain rewards or suffer consequences.
    """.strip()
    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)


def draw_page_2(renderer: Renderer) -> None:
    """Draws the second page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
Each battle consists of a series of turns where first the player takes their turn, then the enemy takes their turn.

At the start of each turn, the player draws 5 cards from their deck. Their energy is reset to 3.
During the player's turn, they can play cards from their hand by paying their energy cost.

At the end of your turn, you discard any remaining cards in your hand to the discard pile where played cards also land.
If your deck runs out of cards, your discard pile will be shuffled back in.
    """.strip()

    sx_gate_card = registry.CARDS_BY_NAME["SX Gate"]

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)
    renderer.draw_text(10, 18, "[CARD 1]", text_align=TextAlign.center)
    sx_gate_card.render(4, 19, renderer)

    renderer.draw_box(19, 21, 6, 2, BoxStyle.double)
    renderer.draw_text(
        19 + 3,
        22,
        "3/3",
        text_align=TextAlign.center,
    )
    renderer.draw_text(
        19 + 3,
        20,
        "Energy",
        text_align=TextAlign.center,
    )

    text = """
By typing in the index of a card in your hand, you can play it. If the card requires targeting enemies, you will be prompted to select them afterwards.

If you have no more cards left to play, you can end your turn by inputting 'X'.
""".strip()

    renderer.draw_text_multiline(30, 20, renderer.width - 34, text)


def draw_page_3(renderer: Renderer) -> None:
    """Draws the third page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
In each battle, you will face off against one or more enemies.
Each enemy is represented by a single qubit. The operations you play on an enemy will target that qubit.

Your goal is to measure an enemy's qubit in the │1❭ state to defeat them. You can do this by:
    - playing operations that put the qubit into the │1❭ state and then measuring them
      with a measurement card.
    - just putting the qubit into a superposition close to the │1❭ state and hoping that the
      measurement collapses it into the │1❭ state (accepting the risk of measuring the enemy
      in the │0❭ state instead and having to start from scratch).
    """.strip()

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)

    measure_card = registry.CARDS_BY_NAME["Observe"]
    measure_card.render(4, 20, renderer)

    enemy_1 = z_spider.ZSpiderEnemy()
    enemy_1.render(26, 21, renderer)
    enemy_1_width, enemy_1_height = enemy_1.get_rendered_size()
    renderer.draw_text(26 + enemy_1_width // 2, 19, enemy_1.name, text_align=TextAlign.center)
    enemy_1_hp_state = "0.6│0❭ + 0.8│1❭"
    renderer.draw_text(26 + enemy_1_width // 2, 22 + enemy_1_height, enemy_1_hp_state, text_align=TextAlign.center)

    renderer.draw_text(26 + enemy_1_width + 5, 22 + enemy_1_height, "⊗")

    x = 26 + enemy_1_width + 10
    enemy_2 = x_spider.XSpiderEnemy()
    enemy_2.render(x, 21, renderer)
    enemy_2_width, enemy_2_height = enemy_2.get_rendered_size()
    renderer.draw_text(x + enemy_2_width // 2, 19, enemy_2.name, text_align=TextAlign.center)
    enemy_2_hp_state = "│0❭"
    renderer.draw_text(x + enemy_2_width // 2, 22 + enemy_2_height, enemy_2_hp_state, text_align=TextAlign.center)


def draw_page_4(renderer: Renderer) -> None:
    """Draws the fourth page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
If the enemies' states are not separable (due to entanglement), the game no longer indicates their individual states.

Of course, measurement operations can still be performed on entangled qubits to break the entanglement.

Multi-target operations can be used to affect multiple enemies simultaneously.
    """.strip()

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)

    measure_card = registry.CARDS_BY_NAME["CX Gate"]
    measure_card.render(4, 20, renderer)

    enemy_1 = z_spider.ZSpiderEnemy()
    enemy_1.render(26, 21, renderer)
    enemy_1_width, _enemy_1_height = enemy_1.get_rendered_size()
    renderer.draw_text(26 + enemy_1_width // 2, 19, enemy_1.name, text_align=TextAlign.center)

    x = 26 + enemy_1_width + 10
    enemy_2 = x_spider.XSpiderEnemy()
    enemy_2.render(x, 21, renderer)
    enemy_2_width, enemy_2_height = enemy_2.get_rendered_size()
    renderer.draw_text(x + enemy_2_width // 2, 19, enemy_2.name, text_align=TextAlign.center)

    enemy_hp_state = "0.6│00❭ + 0.8│11❭"
    renderer.draw_text(26 + enemy_1_width + 5, 22 + enemy_2_height, enemy_hp_state, text_align=TextAlign.center)


def draw_page_5(renderer: Renderer) -> None:
    """Draws the fifth page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
If you do not manage to defeat an enemy before your turn ends, it will use an attack of its own.

Each enemy indicates its intended attack during your turn to allow you to prepare.
There are 3 types of attacks:
  - Certain Attacks: Attacks for a fixed amount of damage.
  - Superposition Attacks: Attacks for a random amount of damage, based on the indicated state.
  - Status Attacks: The enemy will perform some quantum operation on itself.

If enemies attack you, you lose HP. HP is not restored automatically, so be sure to preserve it as much as possible.
To do so, you can use cards that grant block. All damage is first deducted from block before applying to HP.
However, block is reset at the end of the turn, so you cannot stock up on it across turns.
    """.strip()

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)

    measure_card = registry.CARDS_BY_NAME["Bloch"]
    measure_card.render(4, 22, renderer)

    enemy_1 = z_spider.ZSpiderEnemy()
    enemy_1.choose_next_attack(attack_index=1)
    enemy_1.render(26, 24, renderer)
    enemy_1_width, _ = enemy_1.get_rendered_size()
    renderer.draw_text(26 + enemy_1_width // 2, 22, enemy_1.name, text_align=TextAlign.center)
    assert enemy_1.intended_attack is not None
    enemy_1.intended_attack.render(26 + enemy_1_width - 1, 23, renderer)

    x = 26 + enemy_1_width + 10
    enemy_2 = x_spider.XSpiderEnemy()
    enemy_2.choose_next_attack(attack_index=1)
    enemy_2.render(x, 24, renderer)
    enemy_2_width, _ = enemy_2.get_rendered_size()
    renderer.draw_text(x + enemy_2_width // 2, 22, enemy_2.name, text_align=TextAlign.center)
    assert enemy_2.intended_attack is not None
    enemy_2.intended_attack.render(x + enemy_2_width + 15, 23, renderer)


def draw_page_5_2(renderer: Renderer) -> None:
    """Draws the seventh page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
    Some enemies can reduce your gate fidelity, which represents how reliably your quantum gates
    are executed. A high fidelity (100%) means your gates always work as intended. A low fidelity
    increases the chance that a gate is corrupted - applying a random Pauli gate (X, Y, or Z)
    instead of the intended one, or fizzling out completely below 30% fidelity.
    Fidelity recovers slightly at the start of each turn, so corrupted gates are not permanent.
    """
    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)

    text2 = """
    Fidelity: 100%      → Gates work perfectly.
    Fidelity: 30-99%    → Gates may be corrupted (random X, Y or Z applied instead).
    Fidelity: < 30%     → Gates may fizzle completely.
    """
    renderer.draw_text_multiline(4, 15, renderer.width - 8, text2)
    enemy_1 = qubling.GreenQublingEnemy()
    enemy_1.choose_next_attack(attack_index=1)
    enemy_1.render(26, 25, renderer)
    enemy_1_width, _ = enemy_1.get_rendered_size()
    renderer.draw_text(26 + enemy_1_width // 2, 22, enemy_1.name, text_align=TextAlign.center)
    assert enemy_1.intended_attack is not None
    enemy_1.intended_attack.render(26 + enemy_1_width - 1, 23, renderer)

    

def draw_page_6(renderer: Renderer) -> None:
    """Draws the sixth page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
After winning a battle, you receive a card reward. Here, you can select one of three cards to add to your deck for the rest of the run.

Pick cards that synergize with your current strategy. As a reminder, smaller decks cycle faster, so, skipping rewards to stay with a lean but efficient deck can often be beneficial.
    """.strip()

    sx_gate_card = registry.CARDS_BY_NAME["SX Gate"]
    observe_gate_card = registry.CARDS_BY_NAME["Observe"]
    cx_gate_card = registry.CARDS_BY_NAME["CX Gate"]

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)
    x = 19
    sx_gate_card.render(x + 4, 18, renderer)
    observe_gate_card.render(x + 24, 18, renderer)
    cx_gate_card.render(x + 44, 18, renderer)
    renderer.draw_text(x + 29, 27, "X - Skip reward", text_align=TextAlign.center)


def draw_page_7(renderer: Renderer) -> None:
    """Draws the seventh page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
Depending on the chosen difficulty, a run consists of a total of 5, 7, 9, or 11 rooms, followed by one boss battle room.

Each individual room is either a normal battle room where you fight a set of enemies, or an event room that triggers a special effect.

In an event room, you can choose one of several different actions that may affect your run.
Depending on the individual room, this may include healing HP or adding cards to your deck.
However, room effects may also have negative effects, so they are often high-risk, high-reward.
    """.strip()

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)


def draw_page_8(renderer: Renderer) -> None:
    """Draws the eighth page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
Each run ends with a boss battle. Bosses are especially powerful enemies that have their own unique abilities and require special strategies to defeat.
They may consist of multiple enemies or phases, they can regularly affect their own state, and some may even survive being measured in the │1❭ state under certain conditions.

To help you prepare for them, you are informed about the boss you have to face at the start of each run.
This information tells you the boss's name and may also provide hints on how to defeat them.
    """.strip()

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)

    boss = registry.BOSSES[0]
    x = 50
    y = 17
    renderer.draw_box(
        x,
        y,
        50,
        10,
        BoxStyle.double,
    )
    renderer.draw_text(x + 2, y + 2, "Your Boss: ")
    renderer.draw_text(x + 2 + len("Your Boss: "), y + 2, boss.name, Color.red)
    renderer.draw_text_multiline(x + 2, y + 4, 27, boss.description)
    boss.render_icon(x + 32, y + 2, renderer)


def draw_page_9(renderer: Renderer) -> None:
    """Draws the ninth page of the how-to scene.

    Args:
        renderer (Renderer): The renderer to draw to.
    """
    text = """
There are two ways to end a run: you can either defeat the boss and win the run, or you can die and lose the run.

In either case, your score will be displayed at the end of the run and you can start a new run from the main menu.




Now that you know everything you need to know about the game, you can start playing!
Good luck, and have fun!
    """.strip()

    renderer.draw_text_multiline(4, 7, renderer.width - 8, text)
