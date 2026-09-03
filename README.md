# eClipseBord_project_Indira_DE25

Dashboard over solar eclipses from NASA's Five Millennium Catalog,
built with FastAPI and Streamlit, deployed to Azure.

Live: eclipse-fullstack-avhabyfdgcarhnfb.swedencentral-01.azurewebsites.net

## Architecture

Two services in a uv workspace:

- **backend** - FastAPI, reads solar.csv with pandas and serves it as JSON
- **frontend** - Streamlit, calls the backend over HTTP and draws the charts

The frontend never touches the data directly, all filtering and
aggregation happens in the backend.

The frontend finds the backend through the BACKEND_URL environment
variable, which is the only thing that changes between environments:

| Where          | BACKEND_URL                                                           |
| -------------- | --------------------------------------------------------------------- |
| Local          | http://127.0.0.1:8000 (default)                                       |
| Docker Compose | http://backend:8000 (service name)                                    |
| Azure          | eclipse-fullstack-avhabyfdgcarhnfb.swedencentral-01.azurewebsites.net |

## Endpoints

| Endpoint                            | Returns                |
| ----------------------------------- | ---------------------- |
| `/eclipses/stats`                   | all eclipses 1900-2100 |
| `/eclipses/number_types`            | count per eclipse type |
| `/eclipses/per_decade`              | count per decade       |
| `/eclipses/type?eclipse_type=Total` | filtered by type       |

## Data

NASA Five Millennium Catalog of Solar Eclipses, 11898 rows from
1999 BCE to 3000 CE. Filtered to 1900-2100 (454 rows) to keep the
API response small. See explorations/eda.ipynb for the cleaning
decisions.

## Run locally

    uv sync --all-packages
    uv run --directory backend/src/backend uvicorn api:app --reload
    uv run --directory frontend/src/frontend streamlit run dashboard.py

## Run with Docker

    docker compose up --build

Frontend on http://localhost:8501, backend on http://localhost:8000

## Deploy

Images are pushed to Azure Container Registry and run as two Web Apps.
Both need WEBSITES_PORT set (8000 and 8501), and the frontend needs
web sockets enabled for Streamlit.

## LLM usage

Used for debugging.
