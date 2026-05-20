# Slay the Psire

This project is a python-based CLI game, imagining a quantum-variant of the classic deckbuilding game ["Slay the Spire"](https://en.wikipedia.org/wiki/Slay_the_Spire).

Some parts of the project are marked as `Student-TODO` - throughout your final project, it will be your task to complete these sections.
Furthermore, you are free to add additional creative features to the game, such as even more cards, enemies, bosses, or events, to show off your quantum computing knowledge.

Some optional features (other than the required ones listed in the task description):

- Even more cards, enemies, or bosses
- Better graphics (currently, the battle-log looks a bit squished and more colors wouldn't hurt)
- Money: Defeating enemies or winning events will earn you money, which can be used in shop Event Rooms to buy cards.
- Card Upgrades: Implement upgraded versions of each card with stronger effects and Event Rooms where cards can be upgraded.
- Relics: Implement special items that can be obtained that grant passive, permanent effects throughout the run (e.g. gain 1 more maximum energy)
- New character classes: On the main menu screen, there is currently only the option to start a run as "The Ironket". Add other characters that have unique starting decks or relics.
- Multi-Act adventure: Rather than having a single boss fight, implement an adventure with 3 consecutive acts players have to defeat in a single run, each with its own set of enemies and bosses getting more and more difficult. Of course, defeating bosses should then also provide extra powerful rewards.
- Room Map: Currently, the player is just thrown from one room to the next. Implement a room map that is shown in-between rooms, allowing the player to see the layout of the whole adventure and maybe even providing multiple paths the player can choose between.

Including different libraries (numpy, qiskit, ...) is allowed, but do not overcomplicate the project with external dependencies.
The project should still be easy to run and understand.

## How to Run

You can start the game from the terminal using

```
uv run main.py
```

or

```
python main.py
```

You can also run the game from your IDE (e.g. to debug), starting from the `main.py` file.
However, keep in mind that this game requires full console knowledge, which is not supported by all IDEs. If you encounter issues, consider using the terminal or a different IDE.

This game should be compatible with Linux, macOS, and all newer versions of Windows.

## How to Play

To get to know the game mechanics, run the game and open the "How to Play" menu from the main menu.
