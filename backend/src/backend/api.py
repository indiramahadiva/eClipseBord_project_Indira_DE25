from fastapi import FastAPI

from backend.data_processing import (
    df,
    number_per_type,
    eclipses_per_decade,
    filtered_types,
)

app = FastAPI()


@app.get("/eclipses/stats")
async def show_data():
    # orient="records" gives a list of dicts, one per eclipse
    return df.to_dict(orient="records")


@app.get("/eclipses/number_types")
async def number_eclipses_per_type():
    # Series -> dict works straight off, keys are already strings
    return number_per_type.to_dict()


@app.get("/eclipses/per_decade")
async def number_eclipses_per_decade():
    # keys here are numpy int64 and JSON can't handle that
    # so converting to str/int manually
    return {str(k): int(v) for k, v in eclipses_per_decade.items()}


@app.get("/eclipses/type")
async def filter_eclipse_type(eclipse_type: str):
    # eclipse_type comes in as a query param, e.g. ?eclipse_type=total
    return filtered_types(eclipse_type).to_dict(orient="records")
