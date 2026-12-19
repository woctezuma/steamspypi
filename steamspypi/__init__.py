from .api import get_api_parameters, get_api_request_requirements
from .compatibility import check_request, fix_request
from .download import DownloadError, download, get_api_endpoint, get_api_url, get_default_data_request
from .download_all import download_all_pages
from .load import (
    load,
    load_app_ids,
    prepare_data_before_saving_to_file,
    print_data,
)
from .utils import (
    get_cached_database_filename,
    get_current_day_as_str,
    get_data_folder,
    get_file_name_suffix,
)

__version__ = "1.1.1"

__all__ = [
    "DownloadError",
    "check_request",
    "download",
    "download_all_pages",
    "fix_request",
    "get_api_endpoint",
    "get_api_parameters",
    "get_api_request_requirements",
    "get_api_url",
    "get_cached_database_filename",
    "get_current_day_as_str",
    "get_data_folder",
    "get_default_data_request",
    "get_file_name_suffix",
    "load",
    "load_app_ids",
    "prepare_data_before_saving_to_file",
    "print_data",
]
