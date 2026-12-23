# Tool for the database
import sqlite3
# Tool for working with file locations
from pathlib import Path
# Tool for drawing charts
import matplotlib.pyplot as plt

# The folder this program is in
folder = Path(__file__).parent
connection = sqlite3.connect(folder / "delays.db")

# SQL: the 10 lines with the highest average delay
rows = connection.execute("""
    SELECT line, AVG(delay) AS average
    FROM departures
    WHERE delay <= 120          -- skip unrealistic and unknown values
    GROUP BY line
    ORDER BY average DESC
    LIMIT 10
""").fetchall()
connection.close()

# Split the results into two lists
lines = [row[0] for row in rows]
averages = [row[1] for row in rows]

# Draw a bar chart
plt.bar(lines, averages)
plt.title("Average delay by line at Essen Hbf")
plt.ylabel("Minutes")
plt.xticks(rotation=45)  # tilt the names so they fit
plt.tight_layout()

# Save it as a picture, then show it
plt.savefig(folder / "chart.png")
plt.show()