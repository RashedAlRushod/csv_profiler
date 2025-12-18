    # read a CSV as a list of rows (each row is a dict of strings)
from __future__ import annotations # must be on top
from csv import DictReader
from pathlib import Path



def read_csv_rows(path: str | Path) -> list[dict[str, str]]:
    """Read CSV as a list of rows (each row is a dict of strings)."""
    path = Path(path)
    if path.exists() is False:
        raise FileNotFoundError(f"Error: The file at {path} does not exist.") # day3 task
    with path.open("r", encoding="utf-8") as file:
        reader = DictReader(file) # read the data from a file (eg. CSV) and present it as a sequence of dictionaries (rows)
        rows = [row for row in reader] # for each row in the reader, add it to the list of rows
        if rows == []:
            raise ValueError(f"CSV has no found.") # day3 task
    return rows

# result_data = read_csv_rows(r"C:\Users\rashe\sdaia_bootcamp\csv_profiler\data\sample.csv")
# result_data = read_csv_rows("data\sample.csv")
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = BASE_DIR / "data" / "sample.csv"
result_data = read_csv_rows(DATA_PATH)
# print(result_data)














