import requests

from src import config


def fetch_season(season):
    """Ambil data liga untuk satu musim dari FotMob (mengembalikan dict JSON)."""
    r = requests.get(
        config.BASE_URL,
        params={"id": config.LEAGUE_ID, "ccode3": config.CCODE3, "season": season},
        headers=config.HEADERS,
        timeout=config.TIMEOUT,
    )
    r.raise_for_status()
    return r.json()