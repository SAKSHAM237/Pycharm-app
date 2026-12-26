<div align="center">

# Iris Flower Analysis Dashboard (`Pycharm-app`)

**Interactive Python data visualization web app built with Dash, Plotly Express, and Flask, ready for local execution and Render deployment.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Dash](https://img.shields.io/badge/Dash-4.5-008DE4?logo=plotly&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-7.1-3F4F75?logo=plotly&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)
![Gunicorn](https://img.shields.io/badge/Gunicorn-27.0-499848?logo=gunicorn&logoColor=white)

[GitHub](https://github.com/SAKSHAM237)

</div>

---

## Overview

**Pycharm-app** is a lightweight Plotly Dash web application centered on the classic **Iris dataset** (`plotly.express.data.iris()`). Users select a flower species from an interactive dropdown (`Setosa`, `Versicolor`, or `Virginica`) to dynamically filter and plot sepal dimensions (`sepal_width` vs. `sepal_length`). The repository also includes a compatibility wrapper (`a2.py`) and a Dash Bootstrap Components sandbox (`examples/a1.py`).

---

## Key Components

- **Standalone Iris Dashboard (`app.py`):**
  - Exposes both the Dash `app` instance and the underlying Flask WSGI `server` object (`gunicorn app:server`).
  - Renders a species selector (`dcc.Dropdown`, defaulting to `setosa` with `clearable=False`) linked via `@app.callback` to a `dcc.Graph` scatter plot (`px.scatter`).
  - Environment-aware startup (`run_app()`): detects the `PORT` environment variable to bind `0.0.0.0:$PORT` with debug disabled in production (such as Render), and falls back to `127.0.0.1:8050` with `debug=True` locally.
- **Compatibility Entry Point (`a2.py`):** Re-exports `app`, `df`, `run_app`, `server`, and `update_graph` from `app.py`.
- **Bootstrap Markdown Sandbox (`examples/a1.py`):** Minimal `dash-bootstrap-components` (`dbc.themes.SOLAR`) example mirroring a live `dbc.Input` text field into `dcc.Markdown`.
- **Starter Script (`main.py`):** Initial PyCharm Python boilerplate script.

---

## Project Structure

```text
Pycharm-app/
├── examples/
│   └── a1.py            # Dash + Bootstrap (SOLAR theme) live Markdown input example
├── app.py               # Main Iris Flower Analysis Dash app & WSGI server
├── a2.py                # Re-exports app, server, df, run_app, update_graph
├── main.py              # Initial PyCharm starter script
├── Procfile             # Gunicorn web process definition
├── render.yaml          # Render Blueprint (Python web service config)
└── requirements.txt     # Pinned Python dependencies
```

---

## Getting Started

### 1. Create a Virtual Environment & Install Dependencies

```bash
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Run Locally

```bash
python app.py
```

The development server starts at `http://127.0.0.1:8050`.

To run the Dash Bootstrap Components example instead:

```bash
python examples/a1.py
```

---

## Deployment (Render / WSGI)

Both [`render.yaml`](render.yaml) and [`Procfile`](Procfile) are preconfigured to serve the Flask WSGI server via Gunicorn:

```bash
gunicorn app:server --bind 0.0.0.0:$PORT
```

| File | Purpose |
| --- | --- |
| `render.yaml` | Defines the `pycharm-app` Render Python web service (`pip install -r requirements.txt` build, Gunicorn start) |
| `Procfile` | Declares the `web` process for PaaS hosts (`gunicorn app:server --bind 0.0.0.0:$PORT`) |
