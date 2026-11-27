from pathlib import Path

# Path (relatif terhadap root proyek, bukan folder kerja saat ini)
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "outputs" / "raw"
PROCESSED_DIR = ROOT / "outputs" / "processed"

# Sumber data
BASE_URL = "https://www.fotmob.com/api/data/leagues"
LEAGUE_ID = 8983
CCODE3 = "IDN"
REFERER = "https://www.fotmob.com/leagues/8983/overview/super-league"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/130.0 Safari/537.36",
    "Referer": REFERER,
    "Accept": "application/json",
}

# Parameter scraping
SEASONS = ["2021/2022", "2022/2023", "2023/2024", "2024/2025", "2025/2026"]
KIND = "all"           # "all", "home", atau "away"
TIMEOUT = 15           # detik
REQUEST_DELAY = 2      # jeda antar request, detik

# Pemetaan kolom JSON FotMob -> nama kolom di CSV
MAPPING = {
    "idx": "#", "name": "Team", "played": "PL",
    "wins": "W", "draws": "D", "losses": "L",
    "goalConDiff": "GD", "pts": "PTS", "deduction": "Deduction",
}

# Urutan kolom akhir
COLUMNS = ["#", "Team", "PL", "W", "D", "L", "GF", "GA", "GD", "Deduction", "PTS"]