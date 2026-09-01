import pandas as pd
from backend.constants import DATA_PATH

df = pd.read_csv(DATA_PATH / "solar.csv")


# NASA uses codes like "T", "Tm", "A-" - first letter is what we actually want
ECLIPSE_TYPES = {"P": "Partial", "A": "Annular", "T": "Total", "H": "Hybrid"}


def to_signed(coord):
    # "33.3W" -> -33.3, maps need negative numbers for west/south
    value = float(coord[:-1])
    return -value if coord[-1] in {"S", "W"} else value


# tried to_datetime first but it breaks, oldest date is 1999 BCE
# just grabbing the year off the front instead

df["Year"] = df["Calendar Date"].str.split().str[0].astype(int)
df["Type"] = df["Eclipse Type"].str[0].map(ECLIPSE_TYPES)

df["lat"] = df["Latitude"].map(to_signed)
df["lon"] = df["Longitude"].map(to_signed)

# these are empty for partial eclipses (no path of totality)
# NaN crashes the JSON response so filling them
df["Path Width (km)"] = pd.to_numeric(df["Path Width (km)"], errors="coerce").fillna(0)
df["Central Duration"] = df["Central Duration"].fillna("none")

# full file is ~12k rows, way too much to send every time
df = df.query("1900 <= Year <= 2100").reset_index(drop=True)

# for the charts
number_per_type = df["Type"].value_counts()
eclipses_per_decade = (df["Year"] // 10 * 10).value_counts().sort_index()


def filtered_types(eclipse_type):
    # strip/capitalize so "total", "TOTAL" etc all work in the url
    eclipse_type = eclipse_type.strip().capitalize()
    return df.query("Type == @eclipse_type")
