from __future__ import annotations

import logging
from typing import Any

import requests

from steamspypi.compatibility import check_request, fix_request

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT_SECONDS = 30


class DownloadError(RuntimeError):
    pass


def get_api_url() -> str:
    return "https://steamspy.com"


def get_api_endpoint() -> str:
    return "/api.php"


def get_default_data_request() -> dict[str, str]:
    # Download Steam's whole catalog of applications
    data_request = {}
    data_request["request"] = "all"
    data_request["page"] = "0"

    logger.info("Limited to 1000 games for this request (page=%s)", data_request["page"])

    return data_request


def download(
    data_request: dict[str, Any],
    url: str | None = None,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    if url is None:
        url = get_api_url() + get_api_endpoint()

    is_request_correct = check_request(data_request)

    data_request = fix_request(data_request)

    if not is_request_correct:
        message = "Incorrect request: download is cancelled."
        logger.error(message)
        raise ValueError(message)

    try:
        response = requests.get(url=url, params=data_request, timeout=timeout)
    except requests.RequestException as exc:
        raise DownloadError(f"Request to {url} failed: {exc}") from exc

    if not response.ok:
        message = f"Request to {url} failed with HTTP status {response.status_code}."
        logger.warning(message)
        raise DownloadError(message)

    try:
        data = response.json()
    except ValueError as exc:
        raise DownloadError(f"Response from {url} was not valid JSON.") from exc

    if not isinstance(data, dict):
        raise DownloadError(f"Response from {url} was not a JSON object.")

    return data


if __name__ == "__main__":
    data = download({"request": "appdetails", "appid": "573170"})

    print(data)
