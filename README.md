# Applied Data Science Capstone - SpaceX Falcon 9 Landing Prediction

This repository contains the completed technical deliverables for the IBM Applied Data Science Capstone project.

## Project question

Can historical Falcon 9 mission characteristics be used to predict whether the first stage lands successfully?

## Repository contents

| File | Purpose |
|---|---|
| `01_Data_Collection_API.ipynb` | SpaceX API collection workflow |
| `02_Data_Collection_Web_Scraping.ipynb` | Web-scraping workflow and validation method |
| `03_Data_Wrangling.ipynb` | Cleaning, target definition, and feature preparation |
| `04_EDA_SQL.ipynb` | SQLite exploratory queries and results |
| `05_EDA_Visualization.ipynb` | Visual exploratory data analysis |
| `06_Interactive_Folium_Map.ipynb` | Interactive launch-site mapping |
| `07_Plotly_Dash.ipynb` | Dashboard methodology and usage |
| `spacex_dash_app.py` | Runnable Plotly Dash application |
| `08_Machine_Learning_Prediction.ipynb` | Classification comparison and held-out results |
| `spacex_launch_dash.csv` | Packaged historical course dataset used consistently across analysis |
| `requirements.txt` | Python dependencies |

## Reproducible results in the packaged dataset

- Historical records: **56**
- Launch-site labels: **4**
- Observed first-stage landing-success rate: **42.9%**
- Highest launch-site success proportion: **KSC LC-39A (76.9%)**
- Average payload mass: **3,697 kg**
- Best held-out classifier on the fixed 75/25 split: **SVM (100.0% accuracy)**

> The machine-learning dataset is small, so test accuracy is presented as a course-project result rather than a production-readiness claim.

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python spacex_dash_app.py
```

## Final report

The final PDF presentation summarizes the methodology, SQL/EDA findings, Folium map, Plotly Dash dashboard, classification results, conclusions, and additional insights.

Repository URL: https://github.com/IslamSaqer/Applied-Data-Science-Capstone
