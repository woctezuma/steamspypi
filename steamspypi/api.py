from __future__ import annotations


def get_api_parameters() -> list[str]:
    return [
        "request",
        "appid",
        "genre",
        "tag",
        "page",
    ]


def get_api_request_requirements() -> dict[str, list[str]]:
    # For each acceptable request value, specify the required API parameters to be filled in.
    return {
        "appdetails": ["appid"],
        "genre": ["genre"],
        "tag": ["tag"],
        "top100in2weeks": [],
        "top100forever": [],
        "top100owned": [],
        "all": ["page"],
    }


if __name__ == "__main__":
    api_parameters = get_api_parameters()
    api_request_values = get_api_request_requirements()

    print(api_parameters)
    print(api_request_values)
