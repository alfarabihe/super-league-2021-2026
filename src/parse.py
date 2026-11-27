import pandas as pd

from src import config


def parse_table(lg, season, kind=None):
    """Ubah JSON liga menjadi DataFrame klasemen satu musim."""
    kind = kind or config.KIND

    selected = lg["details"]["selectedSeason"]
    if selected != season:
        raise ValueError(f"Diminta {season}, tetapi yang kembali {selected}")

    df = pd.DataFrame(lg["table"][0]["data"]["table"][kind])

    # Pecah "63-28" menjadi GF (gol memasukkan) dan GA (kebobolan)
    df[["GF", "GA"]] = df["scoresStr"].str.split("-", expand=True).astype(int)

    if "deduction" not in df.columns:
        df["deduction"] = None
    df["deduction"] = pd.to_numeric(df["deduction"]).fillna(0).astype(int)

    cols = [c for c in config.MAPPING if c in df.columns]
    df = df[cols + ["GF", "GA"]].rename(columns=config.MAPPING)

    df = df.sort_values("#").reset_index(drop=True)
    df["GD"] = df["GD"].apply(lambda x: f"{int(x):+d}" if int(x) != 0 else "0")

    # Verifikasi: poin harus konsisten dengan sanksi
    salah = df["PTS"] != 3 * df["W"] + df["D"] + df["Deduction"]
    if salah.any():
        print(f"  PERINGATAN {season}: poin tidak konsisten:\n", df[salah])

    return df[config.COLUMNS]