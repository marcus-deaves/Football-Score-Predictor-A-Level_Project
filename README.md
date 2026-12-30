# Football Score Predictor

A-Level Computer Science project: a Premier League score prediction game built with PySimpleGUI.

Users register and log in (passwords are bcrypt-hashed), see the next seven days of fixtures, click a match to predict the score, and earn points when results come in — 5 points for an exact score, 2 for the correct outcome. Points feed a global leaderboard.

## Running it

1. Install the dependencies: `pip install -r requirements.txt`
2. Copy `Private_info.example.py` to `Private_info.py` and fill in your own bcrypt salt and RapidAPI key (API-Football).
3. Run `Fixture_download.py` to fetch the season's fixtures and results into the CSV files.
4. Run `main.py` to start the game.

## Files

- `main.py` — the main game window: fixture table, prediction entry, points and leaderboards
- `Login_page.py` — login and registration pages, password validation and hashing
- `Fixture_download.py` — pulls fixtures/results from the API-Football API and writes the CSVs
- `test_api.py` — small API test script
- `master_table.csv`, `fixture_list.csv`, `result_list.csv` — generated fixture and result data (2022-23 season)

User accounts, points and predictions are stored locally in CSV files at runtime and are not part of this repository.
