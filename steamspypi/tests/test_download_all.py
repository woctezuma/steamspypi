import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steamspypi.download_all import (
    download_a_single_page,
    download_all_pages,
    get_cooldown,
    get_file_name,
)


class TestDownloadAllMethods(unittest.TestCase):
    def test_get_cooldown(self):
        assert get_cooldown() == 70

    def test_get_file_name(self):
        file_name = get_file_name(3)
        assert file_name.endswith("_steamspy_page_3.json")

    def test_download_a_single_page(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}}

        with mock.patch("steamspypi.download_all.download", return_value=payload) as mock_download:
            data = download_a_single_page(page_no=2)

        assert data == payload
        mock_download.assert_called_once_with({"request": "all", "page": "2"})

    def test_download_all_pages(self):
        pages = {0: {"10": {"name": "Counter-Strike"}}, 1: {"730": {"name": "Counter-Strike: Global Offensive"}}}

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_names = {page_no: str(Path(tmp_dir) / f"page_{page_no}.json") for page_no in pages}

            with (
                mock.patch(
                    "steamspypi.download_all.download",
                    side_effect=lambda data_request: pages[int(data_request["page"])],
                ),
                mock.patch("steamspypi.download_all.get_file_name", side_effect=lambda page_no: file_names[page_no]),
                mock.patch("steamspypi.download_all.get_some_sleep") as mock_sleep,
            ):
                data = download_all_pages(num_pages=2)

            assert data == {"10": {"name": "Counter-Strike"}, "730": {"name": "Counter-Strike: Global Offensive"}}
            mock_sleep.assert_called_once()

    def test_download_all_pages_stops_on_empty_page(self):
        pages = {0: {"10": {"name": "Counter-Strike"}}, 1: {}}

        with tempfile.TemporaryDirectory() as tmp_dir:
            file_names = {page_no: str(Path(tmp_dir) / f"page_{page_no}.json") for page_no in pages}

            with (
                mock.patch(
                    "steamspypi.download_all.download",
                    side_effect=lambda data_request: pages[int(data_request["page"])],
                ),
                mock.patch("steamspypi.download_all.get_file_name", side_effect=lambda page_no: file_names[page_no]),
                mock.patch("steamspypi.download_all.get_some_sleep"),
            ):
                data = download_all_pages(num_pages=3)

            assert data == {"10": {"name": "Counter-Strike"}}


if __name__ == "__main__":
    unittest.main()
