from pathlib import Path
from unittest import mock
import my_info

def test_my_home_returns_correct_value():
    with mock.patch.object(Path, "home", autospec=True) as home:
        home.return_value = "/users/fake_user"
        value = my_info.home_dir()
        assert value == "/users/fake_user"


def test_my_home_is_called():
    with mock.patch.object(Path, "home", autospec=True) as home:
        my_info.home_dir()
        home.assert_called_once()
    # check to see if Path.home() was called