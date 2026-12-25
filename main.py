import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def main():
    print("=" * 50, flush=True)
    print("SALES DATA ANALYSIS SYSTEM", flush=True)
    print("=" * 50, flush=True)

    scripts = [
        "data_cleaning.py",
        "sales_report.py",
        "export_report.py"
    ]

    for script in scripts:
        print(f"\nRunning {script}...", flush=True)

        subprocess.run(
            [sys.executable, str(BASE_DIR / script)],
            cwd=BASE_DIR,
            check=True
        )

    print("\n" + "=" * 50)
    print("PROJECT EXECUTED SUCCESSFULLY")
    print("All reports generated successfully.")
    print("=" * 50)


if __name__ == "__main__":
    main()
