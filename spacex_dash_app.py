"""Interactive Plotly Dash dashboard for the IBM SpaceX capstone."""
from pathlib import Path
import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

DATA = Path(__file__).with_name("spacex_launch_dash.csv")
df = pd.read_csv(DATA)

app = Dash(__name__)
app.title = "Falcon 9 Landing Dashboard"

site_options = [{"label": "All Sites", "value": "ALL"}] + [
    {"label": s, "value": s} for s in sorted(df["Launch Site"].unique())
]

app.layout = html.Div([
    html.H1("SpaceX Falcon 9 Landing Success Dashboard",
            style={"textAlign": "center"}),
    html.P("Filter by launch site and payload range to explore landing outcomes."),
    dcc.Dropdown(id="site", options=site_options, value="ALL", clearable=False),
    dcc.RangeSlider(
        id="payload",
        min=float(df["Payload Mass (kg)"].min()),
        max=float(df["Payload Mass (kg)"].max()),
        value=[float(df["Payload Mass (kg)"].min()),
               float(df["Payload Mass (kg)"].max())],
        tooltip={"placement": "bottom", "always_visible": False},
    ),
    dcc.Graph(id="success-pie"),
    dcc.Graph(id="payload-scatter"),
])

@app.callback(
    Output("success-pie", "figure"),
    Output("payload-scatter", "figure"),
    Input("site", "value"),
    Input("payload", "value"),
)
def update_dashboard(site, payload_range):
    dff = df[df["Payload Mass (kg)"].between(payload_range[0], payload_range[1])]
    if site != "ALL":
        dff = dff[dff["Launch Site"] == site]

    pie = px.pie(
        dff, names="class",
        title="Landing Outcome Distribution (0 = non-success, 1 = success)",
        hole=0.35,
    )
    scatter = px.scatter(
        dff,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        hover_data=["Flight Number", "Launch Site"],
        title="Payload Mass vs Landing Outcome",
    )
    scatter.update_yaxes(tickmode="array", tickvals=[0, 1])
    return pie, scatter

if __name__ == "__main__":
    app.run(debug=True)
