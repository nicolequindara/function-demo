import random
import string

_url_store: dict[str, str] = {}  # short_code -> long_url


def _generate_short_code() -> str:
    while True:
        letters = "".join(random.choices(string.ascii_lowercase, k=3))
        numbers = "".join(random.choices(string.digits, k=3))
        short_code = f"{letters}{numbers}"
        if short_code not in _url_store:
            return short_code


def get_long_url(short_code: str) -> str:
    return _url_store[short_code]


def get_or_create_short_url(long_url: str, force_new: bool = True) -> str:
    if not force_new:
        for short_code, stored_long_url in _url_store.items():
            if stored_long_url == long_url:
                return short_code

    short_code = _generate_short_code()
    _url_store[short_code] = long_url
    return short_code
