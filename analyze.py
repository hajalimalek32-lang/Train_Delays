
import sqlite3
from pathlib import Path

# Open the database
connection = sqlite3.connect(Path(__file__).parent / "delays.db")


query = """
    SELECT line,
           COUNT(*) AS departures,           -- how many we saved
           SUM(delay >= 5) AS late,          -- how many were 5+ min late
           ROUND(AVG(delay), 1) AS average   -- average delay in minutes
    FROM departures
    WHERE delay <= 120                       -- skip unrealistic and unknown values
    GROUP BY line                            -- one result per line
    ORDER BY late DESC, average DESC         -- worst first
"""

for line, departures, late, average in connection.execute(query):
    print(line, "| saved:", departures, "| late:", late, "| average:", average, "min")

connection.close()