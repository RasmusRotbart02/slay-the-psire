"""This module contains different functions to access registered game data such as rooms and bosses.

New rooms and bosses can be added to the game by modifying the lists below.
"""

from __future__ import annotations

import random
from typing import TYPE_CHECKING

from src.game.cards.specific_cards.bloch import BlochCard
from src.game.cards.specific_cards.cx_gate import CXGateCard
from src.game.cards.specific_cards.measure import MeasureCard
from src.game.cards.specific_cards.s_gate import SGateCard
from src.game.cards.specific_cards.sdg_gate import SdgGateCard
from src.game.cards.specific_cards.sx_gate import SXGateCard
from src.game.cards.specific_cards.h_gate import HGateCard
from src.game.cards.specific_cards.sxdg_gate import SXdgGateCard
from src.game.cards.specific_cards.sy_gate import SYGateCard
from src.game.cards.specific_cards.sydg_gate import SYdgGateCard
from src.game.cards.specific_cards.t_gate import TGateCard
from src.game.cards.specific_cards.tdg_gate import TdgGateCard
from src.game.cards.specific_cards.x_gate import XGateCard
from src.game.cards.specific_cards.y_gate import YGateCard
from src.game.cards.specific_cards.z_gate import ZGateCard
from src.game.cards.specific_cards.reset import ResetCard
from src.game.cards.specific_cards.energize import EnergizeCard
from src.game.cards.specific_cards.blur import BlurCard
from src.game.cards.specific_cards.reboot import RebootCard

from src.game.enemies.bosses.boss import Boss
from src.game.enemies.bosses.boss_1 import EntropyEngineBoss
from src.game.enemies.bosses.boss_2 import EntanglerBoss
from src.game.enemies.bosses.boss_3 import EventHorizonBoss
from src.game.enemies.bosses.superconductor_boss import SuperconductorBoss
from src.game.enemies.normal_enemies.x_spider import XSpiderEnemy
from src.game.enemies.normal_enemies.z_spider import ZSpiderEnemy
from src.game.enemies.normal_enemies.pauli_parasite import PauliParasiteEnemy
from src.game.enemies.normal_enemies.hadamard_snake import HadamardSnakeEnemy
from src.game.enemies.normal_enemies.twisted_vines import TwistedVinesEnemy
from src.game.enemies.normal_enemies.ominous_egg import OminousEggEnemy
from src.game.enemies.normal_enemies.qubling import RedQublingEnemy, GreenQublingEnemy 

from src.game.events.beamsplitt import BeamSplitterEvent
from src.game.events.heal_event import HealEvent
from src.game.rooms.battle_room import BattleRoom
from src.game.rooms.event_room import EventRoom

if TYPE_CHECKING:
    from src.game.cards.card import Card
    from src.game.rooms.room import Room

ALL_CARDS = [
    # ── Special Cards ─────────────────────────────────────
    BlochCard(),
    MeasureCard(),
    EnergizeCard(),
    BlurCard(),
    ResetCard(),
    RebootCard(),
    # ── Gate Cards ────────────────────────────────────────
    CXGateCard(),
    SXGateCard(),
    HGateCard(),
    ZGateCard(),
    SGateCard(),
    SdgGateCard(),
    SXdgGateCard(),
    SYGateCard(),
    SYdgGateCard(),
    TGateCard(),
    TdgGateCard(),
    XGateCard(),
    YGateCard(),
    
    # Student-TODO add all added cards here.
]

CARDS_BY_NAME = {card.name: card for card in ALL_CARDS}


POSSIBLE_CARD_REWARDS = [
    # ── Special Cards ─────────────────────────────────────
    EnergizeCard(),
    RebootCard(),
    BlochCard(),
    #BlurCard(),
    # ResetCard(),
    # MeasureCard(),
    # ── Gate Cards ────────────────────────────────────────
    #CXGateCard(),
    # SXGateCard(),
    # HGateCard(),
    # ZGateCard(),
    # SGateCard(),
    # SdgGateCard(),
    # SXdgGateCard(),
    # SYGateCard(),
    # SYdgGateCard(),
    # TGateCard(),
    # TdgGateCard(),
    # XGateCard(),
    # YGateCard(),
    # Student-TODO add further card rewards here.
]

BATTLE_ROOMS = [
    # BattleRoom("ZX Lair", [XSpiderEnemy(), ZSpiderEnemy()]),
    # BattleRoom("Snake Pit", [HadamardSnakeEnemy()]),
    BattleRoom("Mystic Cave", [PauliParasiteEnemy()]),
    #BattleRoom("Overgrown Gardens", [TwistedVinesEnemy(True), TwistedVinesEnemy(False)]),
    # BattleRoom("Dormant Nest", [OminousEggEnemy()]),
    
    #BattleRoom("Noise Chamber 1", [RedQublingEnemy(), GreenQublingEnemy()]),
    #BattleRoom("Noise Chamber 2", [GreenQublingEnemy(), GreenQublingEnemy()]),
    # BattleRoom("Noise Chamber 3", [RedQublingEnemy(), RedQublingEnemy()])
    # Student-TODO add further battle rooms here.
]

EVENT_ROOMS = [
    EventRoom(HealEvent()),
    EventRoom(BeamSplitterEvent())
    # Student-TODO add further event rooms here.
]

BOSSES = [
    SuperconductorBoss(),
    EventHorizonBoss(),
    EntropyEngineBoss(),
    EntanglerBoss(),
    # Student-TODO add your bosses here.
]


def get_random_battle_room() -> BattleRoom:
    """Return a random registered battle room.

    Returns:
        BattleRoom: A random battle room.
    """
    return random.choice(BATTLE_ROOMS).copy()


def get_random_event_room() -> EventRoom:
    """Return a random registered event room.

    Returns:
        EventRoom: A random event room.
    """
    return random.choice(EVENT_ROOMS).copy()


def get_random_boss() -> Boss:
    """Return a random registered boss.

    Returns:
        Boss: A random boss.
    """
    copied_boss = random.choice(BOSSES).copy()
    assert isinstance(copied_boss, Boss)
    return copied_boss


def get_random_room() -> Room:
    """Return a random registered room.

    Returns:
        Room: A random room.
    """
    if random.random() < 0.7:
        return get_random_battle_room()
    return get_random_event_room()


def get_random_card_rewards() -> list[Card]:
    """Return a random list of 3 card rewards.

    Returns:
        List[Card]: A random list of 3 card rewards.
    """
    return [card.copy() for card in random.sample(POSSIBLE_CARD_REWARDS, k=3)]
