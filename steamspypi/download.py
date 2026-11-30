from __future__ import annotations

import logging
from typing import Any

import requests

from steamspypi.compatibility import check_request, fix_request

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT_SECONDS = 30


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
        logger.error("Incorrect request: download is cancelled.")
        return {}

    response = requests.get(url=url, params=data_request, timeout=timeout)

    if not response.ok:
        logger.warning("Request to %s failed with HTTP status %s.", url, response.status_code)
        return {}

    return response.json()


if __name__ == "__main__":
    data = download({"request": "appdetails", "appid": "573170"})

    print(data)
