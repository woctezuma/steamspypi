import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import steamspypi


class TestUtilsMethods(unittest.TestCase):
    def test_get_cache_base_folder_xdg(self):
        with (
            mock.patch("steamspypi.utils.sys.platform", "linux"),
            mock.patch.dict(os.environ, {"XDG_CACHE_HOME": "/tmp/xdg-test"}),
        ):
            assert steamspypi.utils.get_cache_base_folder() == Path("/tmp/xdg-test")

    def test_get_data_folder(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            with mock.patch("steamspypi.utils.get_cache_base_folder", return_value=Path(tmp_dir)):
                data_folder = steamspypi.get_data_folder()

            assert data_folder == Path(tmp_dir) / "steamspypi"
            assert data_folder.is_dir()

    def test_get_current_day_as_str(self):
        dummy_day_as_str = "20200923"
        current_day_as_str = steamspypi.get_current_day_as_str()
        assert len(current_day_as_str) == len(dummy_day_as_str)

    def test_get_file_name_suffix(self):
        file_name_suffix = steamspypi.get_file_name_suffix()
        assert file_name_suffix == "_steamspy.json"

    def test_get_cached_database_filename(self):
        json_filename = steamspypi.get_cached_database_filename()
        assert ".json" in json_filename


if __name__ == "__main__":
    unittest.main()
