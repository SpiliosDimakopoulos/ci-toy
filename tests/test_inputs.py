import shutil

import only_in_src


def test_folder_on_the_path():
    assert only_in_src.NAME


def test_ubuntu_package_is_installed():
    assert shutil.which("figlet")
