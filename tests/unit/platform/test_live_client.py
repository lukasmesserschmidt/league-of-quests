import pytest

from league_of_quests.platform import live_client as live_client_module
from league_of_quests.platform.live_client import LiveClient


@pytest.fixture(autouse=True)
def reset_singleton():
    LiveClient._instances.pop(LiveClient, None)


@pytest.mark.parametrize(
    ("window_title", "window_class", "expected"),
    [
        ("League of Legends (TM) Client", "RiotWindowClass", True),
        ("Other Window", "RiotWindowClass", False),
        ("League of Legends (TM) Client", "OtherClass", False),
        ("Other Window", "OtherClass", False),
    ],
)
def test_is_focused(mocker, window_title, window_class, expected):
    mock_user32 = mocker.MagicMock()
    mock_user32.GetForegroundWindow = mocker.Mock(return_value=123)
    mock_user32.GetWindowTextW = mocker.Mock(
        side_effect=lambda hwnd, buffer, size: buffer.__setattr__("value", window_title)
    )
    mock_user32.GetClassNameW = mocker.Mock(
        side_effect=lambda hwnd, buffer, size: buffer.__setattr__("value", window_class)
    )

    mocker.patch.object(
        live_client_module.ctypes.windll, "user32", mock_user32, create=True
    )

    assert LiveClient().is_focused() is expected
    mock_user32.GetForegroundWindow.assert_called_once_with()
    mock_user32.GetWindowTextW.assert_called_once_with(123, mocker.ANY, mocker.ANY)
    mock_user32.GetClassNameW.assert_called_once_with(123, mocker.ANY, mocker.ANY)


@pytest.mark.parametrize(
    ("hwnd", "expected"),
    [
        (456, 456),
        (0, None),
    ],
)
def test_get_window_handle(mocker, hwnd, expected):
    mock_user32 = mocker.MagicMock()
    mock_user32.FindWindowW = mocker.Mock(return_value=hwnd)

    mocker.patch.object(
        live_client_module.ctypes.windll, "user32", mock_user32, create=True
    )

    assert LiveClient().get_window_handle() == expected
    mock_user32.FindWindowW.assert_called_once_with(
        "RiotWindowClass", "League of Legends (TM) Client"
    )


# TODO: Add test for get_window_rect when window is not found
def test_get_window_rect(mocker):
    mock_user32 = mocker.MagicMock()
    mock_user32.FindWindowW = mocker.Mock(return_value=456)

    mock_user32.GetWindowRect = mocker.Mock(
        side_effect=lambda hwnd, rect_ptr: (
            setattr(rect_ptr._obj, "left", 100),
            setattr(rect_ptr._obj, "top", 200),
            setattr(rect_ptr._obj, "right", 500),
            setattr(rect_ptr._obj, "bottom", 400),
            1,
        )[-1]
    )

    mocker.patch.object(
        live_client_module.ctypes.windll, "user32", mock_user32, create=True
    )

    assert LiveClient().get_window_rect() == (100, 200, 400, 200)
    mock_user32.FindWindowW.assert_called_once_with(
        "RiotWindowClass", "League of Legends (TM) Client"
    )
    mock_user32.GetWindowRect.assert_called_once_with(456, mocker.ANY)
