# Tool for running another Python file
import subprocess
# Tool that tells us which Python is running
import sys
# Tool for waiting
import time
# Tool for working with file locations
from pathlib import Path

program = Path(__file__).parent / "departures.py"

while True:
    subprocess.run([sys.executable, str(program)])  # run departures.py
    print("Waiting 10 minutes. Press Ctrl + C to stop.")
    time.sleep(600)  # 10 minutes