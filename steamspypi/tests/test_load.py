import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import steamspypi


class TestLoadMethods(unittest.TestCase):
    def test_load_from_cache(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}}

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = Path(tmp_dir) / "cached.json"
            file_name.write_text(json.dumps(payload), encoding="utf8")

            with mock.patch("steamspypi.load.download") as mock_download:
                data = steamspypi.load(file_name=file_name)

            assert data == payload
            mock_download.assert_not_called()

    def test_load_downloads_and_caches_when_missing(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}}

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = Path(tmp_dir) / "cached.json"

            with mock.patch("steamspypi.load.download", return_value=payload) as mock_download:
                data = steamspypi.load(file_name=file_name)

            assert data == payload
            mock_download.assert_called_once()
            assert json.loads(file_name.read_text(encoding="utf8")) == payload

    def test_load_app_ids(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}, "10": {"name": "Counter-Strike"}}

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = Path(tmp_dir) / "cached.json"
            file_name.write_text(json.dumps(payload), encoding="utf8")

            app_ids = steamspypi.load_app_ids(file_name=file_name)

        assert app_ids == [10, 730]

    def test_prepare_data_before_saving_to_file(self):
        # fmt: off
        # Reference: https://github.com/psf/black#the-black-code-style

        # mixing single and double quotes
        # Reference: https://stackoverflow.com/a/8710579/
        input_data = {"jsonKey": "jsonValue", "title": "hello world"}

        # fmt: on

        output_data = steamspypi.prepare_data_before_saving_to_file(input_data)
        assert output_data == str(input_data).replace("'", '"')

    def test_print_data(self):
        data = {"appid": "730", "name": "Counter-Strike: Global Offensive"}

        assert steamspypi.print_data(data)

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_name = Path(tmp_dir) / "output.json"

            assert steamspypi.print_data(data, save_filename=file_name)
            assert json.loads(file_name.read_text(encoding="utf8")) == data


if __name__ == "__main__":
    unittest.main()
