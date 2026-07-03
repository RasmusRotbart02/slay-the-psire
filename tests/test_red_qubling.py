from src.game.enemies.normal_enemies.qubling import RedQublingEnemy


def test_red_qubling_damage_increases_each_turn() -> None:
    """The red qubling should grow stronger by 25% each turn."""
    enemy = RedQublingEnemy()

    first_attack = enemy.choose_next_attack()
    assert first_attack.damage == 4

    second_attack = enemy.choose_next_attack()
    assert second_attack.damage == 5

    third_attack = enemy.choose_next_attack()
    assert third_attack.damage == 6
