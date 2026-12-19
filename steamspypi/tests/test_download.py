import unittest
from unittest import mock

import requests

import steamspypi


def make_response(payload, ok=True, status_code=200):
    response = mock.Mock()
    response.ok = ok
    response.status_code = status_code
    response.json.return_value = payload
    return response


class TestDownloadMethods(unittest.TestCase):
    def test_get_api_url(self):
        api_url = steamspypi.get_api_url()
        assert api_url == "https://steamspy.com"

    def test_get_api_endpoint(self):
        api_endpoint = steamspypi.get_api_endpoint()
        assert api_endpoint == "/api.php"

    def test_get_default_data_request(self):
        data_request = steamspypi.get_default_data_request()
        self.assertDictEqual(data_request, {"request": "all", "page": "0"})

    def test_download_all(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}}

        with mock.patch("steamspypi.download.requests.get", return_value=make_response(payload)) as mock_get:
            data_request = {}
            data_request["request"] = "all"
            data_request["page"] = "0"

            data = steamspypi.download(data_request)

        assert data == payload

        _, kwargs = mock_get.call_args
        assert kwargs["params"] == data_request
        assert kwargs["timeout"] > 0

    def test_download_appdetails(self):
        payload = {"appid": "730", "name": "Counter-Strike: Global Offensive"}

        with mock.patch("steamspypi.download.requests.get", return_value=make_response(payload)) as mock_get:
            data_request = {}
            data_request["request"] = "appdetails"
            data_request["appid"] = 730

            data = steamspypi.download(data_request)

        assert data["name"] == "Counter-Strike: Global Offensive"

        _, kwargs = mock_get.call_args
        assert kwargs["params"]["appid"] == "730"

    def test_download_genre(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}}

        with mock.patch("steamspypi.download.requests.get", return_value=make_response(payload)) as mock_get:
            data_request = {}
            data_request["request"] = "genre"
            data_request["genre"] = "Early+Access"

            data = steamspypi.download(data_request)

        assert len(data) > 0

        _, kwargs = mock_get.call_args
        assert kwargs["params"]["genre"] == "Early Access"

    def test_download_tag(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}}

        with mock.patch("steamspypi.download.requests.get", return_value=make_response(payload)) as mock_get:
            data_request = {}
            data_request["request"] = "tag"
            data_request["tag"] = "Early+Access"

            data = steamspypi.download(data_request)

        assert len(data) > 0

        _, kwargs = mock_get.call_args
        assert kwargs["params"]["tag"] == "Early Access"

    def test_download_top100(self):
        payload = {"730": {"name": "Counter-Strike: Global Offensive"}}

        for request in ("top100in2weeks", "top100forever", "top100owned"):
            with mock.patch("steamspypi.download.requests.get", return_value=make_response(payload)):
                data_request = {}
                data_request["request"] = request

                data = steamspypi.download(data_request)

            assert len(data) > 0

    def test_cancel_download(self):
        data_request = {}
        data_request["request"] = "Hello, world!"

        with (
            mock.patch("steamspypi.download.requests.get") as mock_get,
            self.assertRaises(ValueError),
        ):
            steamspypi.download(data_request)

        mock_get.assert_not_called()

    def test_download_failed_response(self):
        with mock.patch(
            "steamspypi.download.requests.get",
            return_value=make_response({}, ok=False, status_code=500),
        ):
            data_request = {}
            data_request["request"] = "all"
            data_request["page"] = "0"

            with self.assertRaisesRegex(steamspypi.DownloadError, "500"):
                steamspypi.download(data_request)

    def test_download_transport_error(self):
        with (
            mock.patch(
                "steamspypi.download.requests.get",
                side_effect=requests.ConnectionError("Connection failed"),
            ),
            self.assertRaisesRegex(steamspypi.DownloadError, "Connection failed"),
        ):
            steamspypi.download({"request": "all", "page": "0"})

    def test_download_invalid_json(self):
        response = make_response({})
        response.json.side_effect = ValueError("Invalid JSON")

        with (
            mock.patch("steamspypi.download.requests.get", return_value=response),
            self.assertRaisesRegex(steamspypi.DownloadError, "not valid JSON"),
        ):
            steamspypi.download({"request": "all", "page": "0"})

    def test_download_non_object_json(self):
        with (
            mock.patch(
                "steamspypi.download.requests.get",
                return_value=make_response([]),
            ),
            self.assertRaisesRegex(steamspypi.DownloadError, "not a JSON object"),
        ):
            steamspypi.download({"request": "all", "page": "0"})


if __name__ == "__main__":
    unittest.main()
