
import requests
from datetime import datetime
import sqlite3
from pathlib import Path

# Ask VRR for departures at Essen Hbf
url = "https://efa.vrr.de/vrr/XML_DM_REQUEST"
params = {
    "outputFormat": "rapidJSON",
    "type_dm": "stop",
    "name_dm": "de:05113:9289",
    "mode": "direct",
    "useRealtime": 1,
    "limit": 15,
}
data = requests.get(url, params=params, timeout=10).json()

# created on first run
connection = sqlite3.connect(Path(__file__).parent / "delays.db")

#  make a table if it doesn't exist yet
connection.execute("""
    CREATE TABLE IF NOT EXISTS departures (
        line TEXT,
        direction TEXT,
        planned TEXT,
        delay INTEGER,
        PRIMARY KEY (line, direction, planned)
    )
""")

for departure in data.get("stopEvents", []):
    line = departure["transportation"].get("number", "?")
    direction = departure["transportation"].get("destination", {}).get("name", "?")
    planned = departure.get("departureTimePlanned")
    live = departure.get("departureTimeEstimated")

    
    delay = None #delay not known
    if planned and live:
        difference = datetime.fromisoformat(live.replace("Z", "+00:00")) - datetime.fromisoformat(planned.replace("Z", "+00:00"))
        delay = round(difference.total_seconds() / 60)

    # save the row but if we already have it weupdate it
    connection.execute(
        "INSERT OR REPLACE INTO departures VALUES (?, ?, ?, ?)",
        (line, direction, planned, delay),
    )
    print(line, "->", direction, "|", delay)


connection.commit()

# count all saved rows
total = connection.execute("SELECT COUNT(*) FROM departures").fetchone()[0]
print("Rows in database:", total)

connection.close()