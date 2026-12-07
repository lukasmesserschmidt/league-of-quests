import pytest

from league_of_quests.platform import user as user_module
from league_of_quests.platform.user import User


@pytest.fixture(autouse=True)
def reset_singleton():
    User._instances.pop(User, None)


def test_get_screen_resolution(mocker):
    get_system_metrics = mocker.patch(
        "league_of_quests.platform.user.ctypes.windll.user32.GetSystemMetrics",
        side_effect=[1920, 1080],
    )

    assert User().get_screen_resolution() == (1920, 1080)
    assert get_system_metrics.call_count == 2


def test_get_dpi_scale(mocker):
    mock_windll = mocker.MagicMock()
    mock_windll.shcore.SetProcessDpiAwareness = mocker.Mock()
    mock_windll.user32.GetDpiForSystem = mocker.Mock(return_value=144)

    mocker.patch.object(user_module.ctypes, "windll", mock_windll, create=True)

    assert User().get_dpi_scale() == 1.5
    mock_windll.shcore.SetProcessDpiAwareness.assert_called_once_with(2)
    mock_windll.user32.GetDpiForSystem.assert_called_once_with()


def test_get_dpi_scale_uses_fallback(mocker):
    mock_windll = mocker.MagicMock()
    mock_windll.shcore.SetProcessDpiAwareness = mocker.Mock()
    mock_windll.user32.GetDpiForSystem = mocker.Mock(side_effect=AttributeError)
    mock_windll.user32.GetDC = mocker.Mock(return_value=123)
    mock_windll.user32.ReleaseDC = mocker.Mock()
    mock_windll.gdi32.GetDeviceCaps = mocker.Mock(return_value=192)

    mocker.patch.object(user_module.ctypes, "windll", mock_windll, create=True)

    assert User().get_dpi_scale() == 2.0
    mock_windll.gdi32.GetDeviceCaps.assert_called_once_with(123, 88)
    mock_windll.user32.ReleaseDC.assert_called_once_with(0, 123)


def test_get_dpi_scale_ignores_dpi_awareness_error(mocker):
    mock_windll = mocker.MagicMock()
    mock_windll.shcore.SetProcessDpiAwareness = mocker.Mock(side_effect=OSError)
    mock_windll.user32.GetDpiForSystem = mocker.Mock(return_value=96)

    mocker.patch.object(user_module.ctypes, "windll", mock_windll, create=True)

    assert User().get_dpi_scale() == 1.0
