# Quake Watch

Quake Watch is a local Streamlit app for exploring earthquake records from the [US Geological Survey catalogue](https://earthquake.usgs.gov/fdsnws/event/1/query). Sign in to search by place, compare magnitudes and edit a local copy of the data.

The included snapshot contains **500 earthquakes** from 30 October to 10 November 2026. You can run the app and tests without an API key or a live data request.

## Run locally

Use Python 3.12. The first installation needs internet access. If you have Git, open a terminal and run the following commands.

```sh
git clone https://github.com/Jasperwong2904/cst1510.git
cd cst1510
```

You can also use **Code → Download ZIP** on GitHub. Extract it and open a terminal in the folder containing `main.py`.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run main.py --server.address=127.0.0.1
```

### macOS or Linux

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run main.py --server.address=127.0.0.1
```

Open the local address printed in the terminal, usually [http://127.0.0.1:8501](http://127.0.0.1:8501). The app creates `DATA/app.db` from the CSV on first use. Stop it with Ctrl+C. To start it again, repeat only the last command for your operating system.

## Try the dashboard

1. On the main page, select **Register**. Choose a new username and a test password of at least eight characters, then sign in under **Log in**.
2. Open **Dashboard**. Leave all magnitude types selected and move **Minimum magnitude** to **5.0**. The original sample gives **36 of 500** events, an average of **5.34** and a maximum of **6.40**. Six events measure exactly 5.0 and count towards the total.
3. On **Data**, select `place`, search for `Solomon` and sort by `mag` with **Largest first** selected. The strongest of the four matches is near Lata in the Solomon Islands.
4. On **Manage**, tick **Prefill a fictional practice row**, add it and note the returned `row_id`. Change that row’s `mag` from 4.9 to 5.0. At the same 5.0 cutoff, the dashboard now shows **37 of 501**. Verify the ID against the `PRACTICE ONLY` label before deleting that row to restore the original count.

All registered users share the local records and can edit them. Use a disposable password. The app stores bcrypt password hashes in SQLite. Git ignores the database, local settings containing secrets and the virtual environment.

## Project structure

| Path | Purpose |
| --- | --- |
| [main.py](main.py) | Initialises SQLite and handles registration, login and logout. |
| [pages/](pages/) | Displays the data table, dashboard and record management forms. |
| [app_model/](app_model/) | Connects to SQLite, verifies passwords, checks sessions and runs record queries. |
| [app_model/magnitude.py](app_model/magnitude.py) | Applies an inclusive minimum magnitude and skips invalid values. |
| [DATA/raw.csv](DATA/raw.csv) | Supplies the seven earthquake fields used by the app. |
| [fetch_data.py](fetch_data.py) | Requests USGS GeoJSON, extracts depth, converts timestamps and saves the CSV. |
| [load_data.py](load_data.py) | Imports the CSV on first use and preserves existing edits on subsequent starts. |
| [tests/](tests/) | Runs offline checks against temporary databases, sample data and a simulated timeout. |

## Run the tests

From the project folder, use a second terminal.

| System | Command |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pytest -q` |
| macOS or Linux | `.venv/bin/python -m pytest -q` |

The expected result is **13 passed**. Seven tests cover accounts, passwords, record changes, search and column validation. Six cover the magnitude filter, API timeout and depth extraction. The earlier 17-test demonstration also included four tests for the optional Ask AI page. This version omits that page, its tests and its external dependency.

## Refresh or restore the records

The saved CSV is enough for normal use. For the commands below, use the same virtual environment’s Python executable shown above.

- `python fetch_data.py` requests up to 500 recent earthquakes of magnitude 2.5 or higher. A successful fetch overwrites `DATA/raw.csv`. Dashboard counts will differ from the example after the new data is imported.
- `python load_data.py` creates any missing tables and leaves existing records alone.
- **Destructive reset** — Stop the app and back up `DATA/app.db` first. Run `python load_data.py --reset-records` to replace all earthquake rows with the current CSV. This discards local edits and preserves user accounts.

## Sources and assistance

This project adapts the Middlesex University CST1510 Week 8 and Week 12 Quake Watch teaching materials. They supplied the USGS snapshot, the original application and the seven retained account and database tests. ChatGPT helped adapt the dashboard and filter, preserve edits during setup, add six tests, check the application and prepare this README.
