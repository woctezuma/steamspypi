from __future__ import annotations

import json
import logging
import tempfile
from pathlib import Path
from typing import Any

from steamspypi.download import DownloadError, download, get_default_data_request
from steamspypi.utils import get_cached_database_filename, get_data_folder

logger = logging.getLogger(__name__)


def _is_valid_database(data: Any) -> bool:
    return isinstance(data, dict) and bool(data)


def load(file_name: str | Path | None = None, url: str | None = None) -> dict[str, Any]:
    if file_name is None:
        file_name = get_data_folder() / get_cached_database_filename()

    file_name = Path(file_name)

    try:
        with file_name.open(encoding="utf8") as f:
            data = json.load(f)
        if not _is_valid_database(data):
            raise ValueError("Invalid cached data")
    except (FileNotFoundError, ValueError):
        logger.info("Downloading and caching data from SteamSpy to %s", file_name)
        data = download(get_default_data_request(), url=url)
        if not _is_valid_database(data):
            raise DownloadError("Downloaded data is not a non-empty JSON object; cache was not written.") from None
        print_data(data, save_filename=file_name)

    return data


def load_app_ids(file_name: str | Path | None = None, url: str | None = None, verbose: bool = True) -> list[int]:
    data = load(file_name=file_name, url=url)

    app_ids = [int(app_id) for app_id in data]

    app_ids = sorted(app_ids, key=int)

    if verbose:
        logger.info("#appIDs = %d", len(app_ids))

    return app_ids


def prepare_data_before_saving_to_file(data_as_json: Any) -> str:
    # Enforce double-quotes instead of single-quotes.
    # Reference: https://stackoverflow.com/a/8710579/
    return json.dumps(data_as_json)


def _write_json_atomic(data: Any, save_filename: str | Path) -> None:
    path = Path(save_filename)
    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as f:
            temporary_path = Path(f.name)
            json.dump(data, f)
        if temporary_path is not None:
            temporary_path.replace(path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def print_data(data: Any, save_filename: str | Path | None = None) -> bool:
    if save_filename is not None:
        _write_json_atomic(data, save_filename)

    else:
        data_as_str = prepare_data_before_saving_to_file(data)
        printable_data = data_as_str.replace(', "', '\n"')

        print(printable_data)

    return True


if __name__ == "__main__":
    data = load()
    app_ids = load_app_ids()
