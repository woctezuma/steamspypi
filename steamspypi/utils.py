from __future__ import annotations

import os
import sys
import time
from pathlib import Path


def get_cache_base_folder() -> Path:
    if sys.platform == "win32":
        local_app_data = os.environ.get("LOCALAPPDATA")
        base_folder = Path(local_app_data) if local_app_data else Path.home() / "AppData" / "Local"
    elif sys.platform == "darwin":
        base_folder = Path.home() / "Library" / "Caches"
    else:
        xdg_cache_home = os.environ.get("XDG_CACHE_HOME")
        base_folder = Path(xdg_cache_home) if xdg_cache_home else Path.home() / ".cache"

    return base_folder


def get_data_folder() -> Path:
    data_folder = get_cache_base_folder() / "steamspypi"
    # Reference: https://stackoverflow.com/a/14364249
    data_folder.mkdir(exist_ok=True, parents=True)

    return data_folder


def get_current_day_as_str(date_format: str = "%Y%m%d") -> str:
    return time.strftime(date_format)


def get_file_name_suffix() -> str:
    return "_steamspy.json"


def get_cached_database_filename() -> str:
    return get_current_day_as_str() + get_file_name_suffix()


if __name__ == "__main__":
    data_folder = get_data_folder()
    json_filename = get_cached_database_filename()

    print(data_folder / json_filename)
