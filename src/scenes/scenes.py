"""This module provides a collection of scenes.

Scenes can be added to the game by adding them to the SCENES dictionary.
The `GameManager` can then access them with `change_scene(name: str)`.
"""

from src.scenes import (
    card_reward_scene,
    credits_scene,
    game_over_scene,
    greetings_scene,
    how_to_scene,
    room_scene,
    start_scene,
    victory_scene,
    observer_scene,
    phase_scene,
    difficulty_scene
)

SCENES = {
    "start": start_scene.StartScene(),
    "how_to": how_to_scene.HowToScene(),
    "credits": credits_scene.CreditsScene(),
    "greetings": greetings_scene.GreetingsScene(),
    "room": room_scene.RoomScene(),
    "card_reward": card_reward_scene.CardRewardScene(),
    "game_over": game_over_scene.GameOverScene(),
    "victory": victory_scene.VictoryScene(),
    "observer": observer_scene.ObserverGreetingsScene(),
    "phase": phase_scene.PhaseWalkerGreetingsScene(),
    "difficulty": difficulty_scene.DifficultyScene()
}
"""A dictionary of scenes, mapping their names to their singleton-style objects."""
