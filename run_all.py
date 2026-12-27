"""Rebuild the whole Kenya GDP nowcast project.

Runs every notebook in order, top to bottom, and saves the outputs inside
each notebook. Stops at the first notebook that fails, so a broken step is
never hidden.

Each quarter:
1. Put the new CBK and KNBS files in data/
2. Run:  python run_all.py
3. Check the nowcast in notebook 05 and add it to data/forecast_tracker.csv
"""

import subprocess
import sys
import time
from pathlib import Path

NOTEBOOKS = [
    "01_quarterly_gdp.ipynb",
    "02_monthly_indicators.ipynb",
    "03_real_terms_and_shocks.ipynb",
    "04_first_model.ipynb",
    "05_nowcast_timing.ipynb",
    "06_sector_split.ipynb",
    "07_outlook.ipynb",
]

here = Path(__file__).parent

for nb in NOTEBOOKS:
    path = here / nb
    if not path.exists():
        sys.exit(f"Missing notebook: {nb}")
    print(f"Running {nb} ...", flush=True)
    start = time.time()
    result = subprocess.run(
        [
            sys.executable, "-m", "jupyter", "nbconvert",
            "--to", "notebook", "--execute", "--inplace",
            "--ExecutePreprocessor.timeout=900",
            "--ExecutePreprocessor.kernel_name=python3",
            str(path),
        ],
        cwd=here,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(result.stderr[-3000:])
        sys.exit(f"Stopped: {nb} failed. Fix it, then run again.")
    print(f"  done in {time.time() - start:.0f} seconds")

print("\nAll notebooks ran. Results are saved in data/.")
subprocess.run([sys.executable, str(here / "grade.py")], cwd=here, check=True)
