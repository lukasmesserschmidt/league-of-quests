from league_of_quests.utils.calculations import interpolate, map_value


def test_interpolate():
    assert interpolate(0, 10, 0) == 0
    assert interpolate(0, 10, 1) == 10
    assert interpolate(0, 10, 0.5) == 5
    assert interpolate(10, 20, 0.25) == 12.5


def test_map_value():
    assert map_value(5, 0, 10, 0, 100) == 50
    assert map_value(0, 0, 10, 0, 100) == 0
    assert map_value(10, 0, 10, 0, 100) == 100
    assert map_value(5, 0, 10, -50, 50) == 0