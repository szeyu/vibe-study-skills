# Code in Notes

## When to add code

Add code only when the reader gains something from running or changing it: real data to fetch, a calculation too long to do by hand, or a simulation. Concept notes (history, definitions, case studies) are better served by tables, numbers worked by hand, and diagrams.

One firm rule: if the note quotes data you fetched (FRED, World Bank, an exchange API), include the code that fetches it and its real output.

## Layout

Lay out every runnable block in three parts, so a reader sees what it does at a glance:

```python
from urllib.request import urlopen

import pandas as pd

# --- Constants ---
FRED_CSV = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}&coed={}"
SERIES = "UNRATE"  # US unemployment rate, %
END = "2025-06-01"  # fixed, so a rerun matches the pasted output
TIMEOUT = 30  # seconds


# --- Functions ---
def fred(series_id):
    """Download one FRED series up to END, indexed by date."""
    url = FRED_CSV.format(series_id, END)
    try:
        with urlopen(url, timeout=TIMEOUT) as response:
            table = pd.read_csv(response, index_col=0, parse_dates=True)
    except OSError as problem:
        raise SystemExit(f"Could not download {series_id}: {problem}")
    return table[series_id]


# --- Run ---
print(fred(SERIES).tail(3))
```

- Constants first: series IDs, URLs, windows, thresholds. The run section holds no magic numbers.
- Small functions, each with a one-line docstring.
- Lines under about 80 characters: break long calls and f-strings.
- A toy block under about 10 lines can skip the banners.
- In a multi-block note, define helpers once in the first block and start later blocks with `# Uses fred() from Step 2.`
- When refactoring, run old and new and require identical output.

## Code a reader can rerun

The code is the source of truth, so it must give any reader the same result:

- **Run command:** before the first block, give one copyable command that installs every library, e.g. `uv run --with pandas python <note-name>.py`. If the note has several blocks, say to save them in order into one file.
- **Source:** fetch straight from the original source, with no local caches, snapshots, or machine-specific paths.
- **Downloads:** set a timeout and fail with a plain message.
- **Updating data:** set a fixed end date.
- **Missing data:** align by date rather than row position and print "n/a" for a gap. Dropping a missing month before `shift(12)` silently compares with 13 months ago.
- **Keys and passwords:** read them from environment variables.
- **Output:** paste the actual output and label it with its run date. If it differs from the prose, fix the prose.

When explaining a program, cover its output, ordering, duplicates, termination, and accepted inputs.
