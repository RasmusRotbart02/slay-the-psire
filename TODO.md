# Slay the Ψre - A Quantum Video Game

Responsible PhD student: Damian Rovara (damian.rovara@tum.de)

## Description:

In this project, you are tasked with developing a CLI-based video game based on quantum computing
principles. “Slay the Ψre” is a Rogue-Like Deckbuilder (look up the terms if you have not heard them before)
based on a popular video game with a similar name.
During the player’s turn, they can spend energy to use cards from their hand to battle enemy monsters. Each
enemy is represented by a quantum state, and each of the player’s cards can be used to affect that state. To
defeat an enemy, the player has to measure the enemy’s state in the $|1\rangle$ computational basis. If a
player cannot defeat the enemy within a turn, the enemy attacks (or scrambles its own state). The player has
to survive several battles and defeat a boss, so they should try to save their health points as much as
possible.
For this project, you will be provided with a skeleton implementation of the game. This implementation
contains a rendering engine for the CLI, the basic components of the game mechanics, and an instruction
page that explains how to play the game. While working on this project, you will complete the skeleton by:

– Implementing a quantum state simulator to represent the enemies’ states.

– Adding further, more creative cards to the game (so it isn’t just a boring collection of 3 different
cards)

– Adding further enemies and at least 3 “Boss Enemies” that introduce additional challenges by
interacting with the underlying quantum state in interesting ways.

Read through the instruction manual in the game in detail to make sure you understand all the rules so that
you can implement them correctly. Find “STUDENT-TODO” comments in the codebase to find the locations
where you should start with your implementation. Follow the README file in the project to learn how to run
the game.

### Completion Criteria:

1) Implement at least the following cards, as well as some additional creative cards (you may change exact
details if necessary):
- [X] Bloch: Gives some fixed amount of block (1 energy)
- [X] sx: Apply SX Gate to target enemy (1 energy)
- [X] measure: if outcome is |1>, enemy dies (1 or 2 energy)
- [X] h: H gate, helps with other types of gates (1 energy)
- [X] cx: apply CX to 2 enemies (1 energy)
- [X] reset: reset opponent to 0, (0 energy)
- [X] z: Z gate, usefule when in |+> state (0 energy)
2) Implement at least 4 new normal enemies and 3 boss enemies with their own sets of attacks and
gimmicks.
- [6/4] enemies
- [3/3] bosses
3) [X] Implement a statevector simulator to run all the operations required above.
4) [X] Implement at least one creative “Event Room” where players can make choices that affect their current
playthrough.
5) Don’t make the game too easy! Play-test it thoroughly to make sure there are no bugs and that the
difficulty is adequate.

### Bonus Tasks
- [X] Even more cards |||||| Maybe add different base measurements??
- [X] Even more enemies
- [ ] Even more bosses
- [ ] Better graphics (currently, the battle-log looks a bit squished and more colors wouldn't hurt)
- [ ] Money: Defeating enemies or winning events will earn you money, which can be used in shop Event Rooms to buy cards.
- [ ] Card Upgrades: Implement upgraded versions of each card with stronger effects and Event Rooms where cards can be upgraded.
- [ ] Relics: Implement special items that can be obtained that grant passive, permanent effects throughout the run (e.g. gain 1 more maximum energy)
- [X] New character classes: On the main menu screen, there is currently only the option to start a run as "The Ironket". Add other characters that have unique starting decks or relics.
- [ ] Multi-Act adventure: Rather than having a single boss fight, implement an adventure with 3 consecutive acts players have to defeat in a single run, each with its own set of enemies and bosses getting more and more difficult. Of course, defeating bosses should then also provide extra powerful rewards.
- [ ] Room Map: Currently, the player is just thrown from one room to the next. Implement a room map that is shown in-between rooms, allowing the player to see the layout of the whole adventure and maybe even providing multiple paths the player can choose between.


### Remaining ToDo's:
- [ ]   Leo / Erasmus: Balancing - Decide which cards to include and what damage monsters deal, also configure starting decks
- [X]   Leo / Erasmus: Bug, when deck is depleted, the players hand is not filled up (discard pile not cycled back to deck)

- [ ]   Leo: Fix Display of Quantum state (Display exceeds window size -> multiple lines)
- [ ]   Leo: Fix Display of "Measure X" and Z cards -> description clips bounds of cards
- [X]   Erasmus: Fix Twised Vines Enemy entanglement
- [X]   Erasmus: Fix issue when player dies and starts new run, HP are negative
- [X]   Erasmus: Finish Battle Log upgrades

Optional: 
- [ ]   Add stats to death / victory screen 
