# SpaceX Launch Records Dashboard (Plotly Dash)
# Run:  python spacex_dash_app.py   then open http://127.0.0.1:8050
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html
from dash.dependencies import Input, Output

# Read the SpaceX launch data into a pandas dataframe
spacex_df = pd.read_csv("spacex_launch_dash.csv")
max_payload = spacex_df["Payload Mass (kg)"].max()
min_payload = spacex_df["Payload Mass (kg)"].min()

# Create a dash application
app = Dash(__name__)

# Dropdown options: "All Sites" first, then every launch site in the data
site_options = [{"label": "All Sites", "value": "ALL"}] + [
    {"label": site, "value": site} for site in sorted(spacex_df["Launch Site"].unique())
]

# Create an app layout
app.layout = html.Div(
    children=[
        html.H1(
            "SpaceX Launch Records Dashboard",
            style={"textAlign": "center", "color": "#503D36", "font-size": 40},
        ),
        # TASK 1: Dropdown list to select the launch site (default = all sites)
        dcc.Dropdown(
            id="site-dropdown",
            options=site_options,
            value="ALL",
            placeholder="Select a Launch Site here",
            searchable=True,
        ),
        html.Br(),
        # TASK 2: Pie chart of successful launches (all sites) or success vs. failed (one site)
        html.Div(dcc.Graph(id="success-pie-chart")),
        html.Br(),
        html.P("Payload range (Kg):"),
        # TASK 3: Slider to select the payload range
        dcc.RangeSlider(
            id="payload-slider",
            min=0,
            max=10000,
            step=1000,
            marks={i: str(i) for i in range(0, 10001, 2500)},
            value=[min_payload, max_payload],
        ),
        # TASK 4: Scatter chart: payload vs. launch outcome, coloured by booster version
        html.Div(dcc.Graph(id="success-payload-scatter-chart")),
    ]
)


# TASK 2: callback for `site-dropdown` (input) -> `success-pie-chart` (output)
@app.callback(
    Output(component_id="success-pie-chart", component_property="figure"),
    Input(component_id="site-dropdown", component_property="value"),
)
def get_pie_chart(entered_site):
    if entered_site == "ALL":
        # Total successful launches (class = 1) for each site
        fig = px.pie(
            spacex_df,
            values="class",
            names="Launch Site",
            title="Total Successful Launches by Site",
        )
    else:
        # Success (1) vs. failed (0) counts for the selected site
        site_df = spacex_df[spacex_df["Launch Site"] == entered_site]
        outcome_counts = site_df["class"].value_counts().reset_index()
        outcome_counts.columns = ["class", "count"]
        fig = px.pie(
            outcome_counts,
            values="count",
            names="class",
            title=f"Total Success Launches for site {entered_site}",
        )
    return fig


# TASK 4: callback for `site-dropdown` + `payload-slider` (inputs) -> scatter chart (output)
@app.callback(
    Output(component_id="success-payload-scatter-chart", component_property="figure"),
    [
        Input(component_id="site-dropdown", component_property="value"),
        Input(component_id="payload-slider", component_property="value"),
    ],
)
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    in_range = spacex_df["Payload Mass (kg)"].between(low, high)
    filtered_df = spacex_df[in_range]
    if entered_site == "ALL":
        title = "Correlation between Payload and Success for all Sites"
    else:
        filtered_df = filtered_df[filtered_df["Launch Site"] == entered_site]
        title = f"Correlation between Payload and Success for site {entered_site}"
    fig = px.scatter(
        filtered_df,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        title=title,
    )
    return fig


# Run the app
if __name__ == "__main__":
    app.run(debug=True)
