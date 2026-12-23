# Train_Delays
A Python project that collects live departures at Essen hbf from VRR, saves them in an SQLite database and shows which lines are late most often.

# How to run
1) Install the library: `python3 -m pip install requests`
2) Collect departures: `python3 departures.py`   or collect every 10 minutes: `python3 auto.py`
3)See the results: `python3 analyze.py`

# What I learned
Using an API and reading JSON
Saving and querying data with SQL
Handling bad data: delays over 120 minutes are left out of the analysis

# Status
In progress: still collecting data.
