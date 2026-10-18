"""
=============================================================
 Airbnb Open Data — MASTER RUNNER
 File   : run_all_analysis.py
 Author : Pratik Patil
 Purpose: Run all 11 analysis steps in order.
          Execute this single script to generate all outputs.
 Usage  : python run_all_analysis.py
=============================================================
"""

import subprocess
import sys
import os
import time

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

PYTHON = sys.executable
BASE   = os.path.dirname(os.path.abspath(__file__))

SCRIPTS = [
    ("01_Python_Analysis/01_data_cleaning/data_cleaning.py",
     "Step 1 - Data Cleaning"),
    ("01_Python_Analysis/02_eda/exploratory_analysis.py",
     "Step 2 - Exploratory Data Analysis"),
    ("01_Python_Analysis/03_price_analysis/price_analysis.py",
     "Step 3 - Price Analysis"),
    ("01_Python_Analysis/04_neighbourhood_analysis/neighbourhood_analysis.py",
     "Step 4 - Neighbourhood Analysis"),
    ("01_Python_Analysis/05_host_analysis/host_analysis.py",
     "Step 5 - Host Analysis"),
    ("01_Python_Analysis/06_availability_analysis/availability_analysis.py",
     "Step 6 - Availability Analysis"),
    ("01_Python_Analysis/07_review_analysis/review_analysis.py",
     "Step 7 - Review Analysis"),
    ("01_Python_Analysis/08_room_type_analysis/room_type_analysis.py",
     "Step 8 - Room Type Analysis"),
    ("02_SQL_Analysis/run_sql_analysis.py",
     "Step 9 - SQL Analysis (SQLite)"),
    ("03_Excel_Analysis/generate_excel_reports.py",
     "Step 10 - Excel Reports"),
    ("04_PowerBI_Analysis/export_powerbi_data.py",
     "Step 11 - Power BI Data Export"),
]

print("=" * 70)
print("  AIRBNB OPEN DATA -- FULL ANALYSIS PIPELINE")
print("=" * 70)
print(f"  Python: {PYTHON}")
print(f"  Base  : {BASE}")
print("=" * 70)

results = []
total_start = time.time()

for script_rel, label in SCRIPTS:
    script_path = os.path.join(BASE, script_rel.replace('/', os.sep))
    if not os.path.exists(script_path):
        print(f"\n  [SKIP] {label}: file not found at {script_path}")
        results.append((label, 'SKIPPED'))
        continue
    print(f"\n{'-'*70}")
    print(f"  >>  {label}")
    print(f"{'-'*70}")
    start = time.time()
    try:
        result = subprocess.run(
            [PYTHON, script_path],
            capture_output=False,
            text=True,
            check=True
        )
        elapsed = time.time() - start
        print(f"\n  [OK] {label} -- DONE ({elapsed:.1f}s)")
        results.append((label, f'OK ({elapsed:.1f}s)'))
    except subprocess.CalledProcessError as e:
        elapsed = time.time() - start
        print(f"\n  [FAIL] {label} -- FAILED with return code {e.returncode} ({elapsed:.1f}s)")
        results.append((label, 'FAILED'))

total_elapsed = time.time() - total_start
print(f"\n{'='*70}")
print("  PIPELINE SUMMARY")
print(f"{'='*70}")
for label, status in results:
    icon = '[+]' if status.startswith('OK') else '[-]' if status == 'FAILED' else '[~]'
    print(f"  {icon}  {label:<45} {status}")
print(f"{'-'*70}")
print(f"  Total time: {total_elapsed:.1f}s")
print(f"{'='*70}")
