"""
Trendify - Main Execution Entrypoint
Run this script to entirely rebuild the data, output analyses, and automatically open visuals.
"""

import os
import subprocess
import webbrowser
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")
DASHBOARD_HTML = os.path.join(BASE_DIR, "dashboard", "index.html")

def run_script(script_name):
    print(f"\n{'='*50}")
    print(f"> Running {script_name}...")
    print(f"{'='*50}")
    script_path = os.path.join(SCRIPTS_DIR, script_name)
    subprocess.run(["python", script_path], check=True)

if __name__ == "__main__":
    print("\n[START] STARTING TRENDIFY PLACEMENT ANALYSIS SYSTEM\n")
    try:
        # 1. Generate & Clean Data (creates placement_data_clean.csv and placement_data_clean.js)
        run_script("generate_dataset.py")
        run_script("data_cleaning.py")

        # 2. Print Analysis to Terminal
        run_script("analysis.py")

        # 3. Open HTML JS Dashboard in Default Browser
        print(f"\n{'='*50}")
        print("> Launching Premium Interactive Dashboard...")
        print(f"{'='*50}")
        # Use abs path for browser
        abs_dashboard = f"file:///{DASHBOARD_HTML.replace(os.sep, '/')}"
        webbrowser.open(abs_dashboard)
        time.sleep(2)

        # 4. Generate & Display Python Visuals
        # (This will block execution until the user closes the 5 Matplotlib windows)
        run_script("visualization.py")

        print("\n[SUCCESS] Trendify execution completed successfully!")

    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] Script {e.cmd} failed with exit code {e.returncode}.")
    except Exception as e:
        print(f"\n[ERROR] UNEXPECTED ERROR: {str(e)}")
