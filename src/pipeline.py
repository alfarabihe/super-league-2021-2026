import json
import time

from src import config
from src.fetch import fetch_season
from src.parse import parse_table


def run(seasons=None, kind=None):
    """Scrap klasemen per musim, simpan JSON mentah dan satu CSV per musim."""
    seasons = seasons or config.SEASONS
    kind = kind or config.KIND

    config.RAW_DIR.mkdir(parents=True, exist_ok=True)
    config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    gagal = []
    for season in seasons:
        tag = season.replace("/", "-")
        try:
            lg = fetch_season(season)
            with open(config.RAW_DIR / f"raw_{tag}.json", "w", encoding="utf-8") as f:
                json.dump(lg, f)

            df = parse_table(lg, season, kind)
            out = config.PROCESSED_DIR / f"klasemen_super_league_{tag}.csv"
            df.to_csv(out, index=False, encoding="utf-8-sig")
            print(f"{season}: {len(df)} tim, PL maks = {df['PL'].max()}, "
                  f"sanksi = {int((df['Deduction'] != 0).sum())} tim -> {out.name}")
        except Exception as e:
            print(f"{season}: GAGAL -> {type(e).__name__}: {e}")
            gagal.append(season)
        time.sleep(config.REQUEST_DELAY)

    print("\nMusim gagal:", gagal or "tidak ada")
    return gagal


if __name__ == "__main__":
    run()