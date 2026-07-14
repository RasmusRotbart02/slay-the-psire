"""This module provides the main entry point for the game."""

from src.game_manager import GameManager


def main() -> None:
    """The main entry point for the game."""
    width = 120 # original 105 new: 113
    height = 31
    game_manager = GameManager(width, height)
    game_manager.start()


if __name__ == "__main__":
    main()
