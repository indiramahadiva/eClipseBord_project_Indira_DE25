import streamlit as st
import httpx
import pandas as pd
import os

# localhost when run directly, docker service name in compose
BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

# Seconds before httpx gives up on a request.
TIMEOUT = 30


def main():
    st.markdown("# eClipseBord")
    st.markdown("Solar eclipses 1900-2100")

    st.write(BASE_URL)

    # only used for the dropdown options below
    stats = httpx.get(f"{BASE_URL}/eclipses/stats", timeout=TIMEOUT).json()
    df = pd.DataFrame(stats)

    st.markdown("## Eclipse types")
    # API returns a dict, needs two columns to plot
    per_type = httpx.get(f"{BASE_URL}/eclipses/number_types", timeout=TIMEOUT).json()
    per_type = pd.DataFrame(list(per_type.items()), columns=["type", "number"])
    st.bar_chart(per_type, x="type", y="number")

    st.markdown("## Eclipses per decade")
    # line chart since decades are ordered
    per_decade = httpx.get(f"{BASE_URL}/eclipses/per_decade", timeout=TIMEOUT).json()
    per_decade = pd.DataFrame(list(per_decade.items()), columns=["decade", "number"])
    st.line_chart(per_decade, x="decade", y="number")

    st.markdown("## Filter by type")
    # filter on the backend instead of in pandas
    eclipse_type = st.selectbox(
        label="Choose eclipse type", options=df["Type"].unique()
    )
    filtered = httpx.get(
        f"{BASE_URL}/eclipses/type?eclipse_type={eclipse_type}", timeout=TIMEOUT
    ).json()
    st.dataframe(filtered)


if __name__ == "__main__":
    main()
