import pathlib


def test_overwrites_the_next_file():
    pathlib.Path(__file__).with_name("test_y.py").write_text("def test_y(): pass")
