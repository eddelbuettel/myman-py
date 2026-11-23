import csv
import re
from datetime import datetime
from importlib import resources
from typing import List, Optional

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def _parse_created(value: str) -> datetime:
    """
    Parses a 'created' timestamp, tolerating fractional seconds of any length.
    """
    text = value.strip()
    try:
        return datetime.strptime(text, DATE_FORMAT)
    except ValueError:
        pass
    head, _, frac = text.partition(".")
    base = datetime.strptime(head, DATE_FORMAT)
    if not frac:
        return base
    digits = re.sub(r"\D", "", frac)[:6].ljust(6, "0")
    return base.replace(microsecond=int(digits))


def load_data(verbose: Optional[bool] = False) -> List[dict]:
    """
    Loads the raw 'myman.csv' data using Python's built-in csv module.

    Returns:
        A list of dictionaries, where each dictionary represents a row.
    """
    records: List[dict] = []
    full_path = resources.files("myman").joinpath("data/myman.csv")
    if verbose:
        print(f"Loading data from: {str(full_path)}")

    try:
        with open(full_path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                post = row.get("post", "").strip()
                man = row.get("man", "").strip()
                created = row.get("created", "").strip()
                records.append(
                    {
                        "quote": post,
                        "target": man,
                        "date_obj": created,
                        "created": _parse_created(created),
                    }
                )

        if verbose:
            print(f"Successfully loaded {len(records)} records.")
        return records

    except FileNotFoundError:
        print(f"Error: The data file '{full_path}' was not found.")
        return []


if __name__ == "__main__":
    data = load_data()
    if data:
        print("Data successfully loaded (first record sample):")
        print(data[0])
