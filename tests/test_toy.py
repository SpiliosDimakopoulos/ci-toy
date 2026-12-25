import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from toy import add


def test_add():
    assert add(2, 3) == 5
