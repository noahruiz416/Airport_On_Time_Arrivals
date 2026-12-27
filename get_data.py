"""Recreate ON_TIME_2.csv, the input of both notebooks, from the original source.

Downloads the November 2021 file of the Bureau of Transportation Statistics (about 28 MB)
and keeps the flights that departed from or arrived in New York State.
"""
import io
import urllib.request
import zipfile

import pandas as pd

URL = ("https://transtats.bts.gov/PREZIP/"
       "On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2021_11.zip")

COLUMNS = {
    "FlightDate": "FL_DATE", "Origin": "ORIGIN", "OriginState": "ORIGIN_STATE_ABR",
    "Dest": "DEST", "DestState": "DEST_STATE_ABR", "DepDelay": "DEP_DELAY",
    "ArrDelay": "ARR_DELAY", "Cancelled": "CANCELLED", "Distance": "DISTANCE",
    "CarrierDelay": "CARRIER_DELAY", "WeatherDelay": "WEATHER_DELAY", "NASDelay": "NAS_DELAY",
    "SecurityDelay": "SECURITY_DELAY", "LateAircraftDelay": "LATE_AIRCRAFT_DELAY",
}

with urllib.request.urlopen(URL) as response:
    archive = zipfile.ZipFile(io.BytesIO(response.read()))
name = next(n for n in archive.namelist() if n.endswith(".csv"))
flights = pd.read_csv(archive.open(name), usecols=list(COLUMNS)).rename(columns=COLUMNS)
flights = flights[(flights["ORIGIN_STATE_ABR"] == "NY") | (flights["DEST_STATE_ABR"] == "NY")]

# The two notebooks spell the extension differently, which matters on Linux.
for path in ("ON_TIME_2.csv", "ON_TIME_2.CSV"):
    flights.to_csv(path, index=False)
print(f"Saved {len(flights)} flights to ON_TIME_2.csv")
