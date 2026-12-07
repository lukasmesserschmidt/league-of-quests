from league_of_quests.utils.hotkey import parse_hotkey


def test_parse_hotkey():
    assert parse_hotkey("[ctrl] + [shift] + [a]") == ["ctrl", "shift", "a"]
    assert parse_hotkey("[ctrl] + [shift] + [a] + [a]") == ["ctrl", "shift", "a"]
    assert parse_hotkey("[ctrl] + [shift] + [invalid_key]") == ["ctrl", "shift"]
    assert parse_hotkey("") == []
    assert parse_hotkey("   ") == []