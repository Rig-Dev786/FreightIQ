# Intelligent Freight Forecasting Model

A 5-day hackathon PoC for intelligent freight forecasting and vessel chartering support for East Coast India ports, aligned to the Ministry of Steel use case under the SIH internal hackathon theme.

## Problem Statement

The transportation and logistics team needs a faster, smarter way to forecast freight rates, recommend suitable vessel types, validate port constraints, and reduce idle time and cost exposure for chartering decisions. This PoC focuses on East Coast India shipping corridors and supports tactical decision-making for steel logistics operations.

## Key Features

- Freight rate forecasting using time-series models
- Vessel-type recommender based on cargo, route, and port constraints
- Port constraint validation for draft, berth, and handling suitability
- Idle-time advisor for operational planning
- Risk alerts for rate spikes, congestion, and schedule deviations
- Cost-savings calculator for charters and routing decisions
- Scenario simulator for comparing freight and logistics outcomes

## Tech Stack

- Python
- Prophet
- Streamlit
- Plotly
- Folium

## Folder Structure

- `app/`: Streamlit dashboard entry point and UI components
- `assets/`: static data and image assets
- `data/`: raw and processed datasets plus data notes
- `docs/`: pitch deck and technical report drafts
- `model/forecasting/`: forecasting model implementation
- `model/recommender/`: vessel and port recommendation logic
- `tests/`: unit and feature checks for model and recommender logic

## Setup Instructions

1. Clone the repository.
2. Create a virtual environment:
   `python -m venv .venv`
3. Activate the environment:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
4. Install dependencies:
   `pip install -r requirements.txt`
5. Run the dashboard:
   `streamlit run app/streamlit_app.py`

## Team Members and Roles

- Team Lead / Problem Owner: overall alignment and use-case validation
- Data & Forecasting Pair: dataset prep, modeling, validation, and metrics
- Logic & Dashboard Pair: recommender logic, app integration, and analytics workflows
- Visuals & Pitch Pair: presentation design, storytelling, and demo readiness
