import pandas as pd, plotly.express as px
from dash import Dash, dcc, html, Input, Output

d = pd.read_csv("spacex_launch_dash.csv").rename(
    columns={
        "Payload Mass (kg)": "kg",
        "Launch Site": "Site",
        "Booster Version Category": "Booster",
    }
)
app = Dash()
app.layout = html.Div(
    [
        html.H2("Falcon 9   /   Landing explorer", style={"margin": "4px 0 10px"}),
        dcc.Dropdown(
            ["All sites"] + list(d.Site.unique()),
            "All sites",
            id="site",
            clearable=False,
        ),
        dcc.Graph(
            id="plot", config={"displayModeBar": False}, style={"height": "360px"}
        ),
        html.B("Payload range (kg)"),
        dcc.RangeSlider(
            0,
            10000,
            step=100,
            value=[0, 10000],
            id="range",
            marks={k: str(k) for k in [0, 2000, 4000, 5500, 8000, 10000]},
        ),
    ],
    style={"fontFamily": "Arial", "color": "#123965", "margin": "15px 28px"},
)


@app.callback(Output("plot", "figure"), Input("site", "value"), Input("range", "value"))
def plot(s, r):
    z = d[d.kg.between(*r)]
    a = z[z["class"] == 1]
    sub = z[z.Site == s] if s != "All sites" else z
    if r == [0, 10000]:
        f = px.pie(
            a
            if s == "All sites"
            else sub.assign(result=sub["class"].map({1: "Landed", 0: "Other"})),
            names="Site" if s == "All sites" else "result",
            title=f"{len(a)} landings by site"
            if s == "All sites"
            else f"{len(sub)} launches at {s}",
            color_discrete_sequence=["#065A9C", "#F18924", "#659DB4", "#273D65"],
        )
        f.update_traces(textinfo="value+percent", textfont_size=17)
    else:
        f = px.scatter(
            sub,
            x="kg",
            y="class",
            color="Booster",
            title=f"{int(sub['class'].sum())} of {len(sub)} launches landed   /   {r[0]:,} to {r[1]:,} kg",
            color_discrete_sequence=[
                "#006ABC",
                "#EF7400",
                "#148568",
                "#633BAB",
                "#B53929",
            ],
        )
        f.update_traces(marker_size=14)
        f.update_yaxes(
            tickvals=[0, 1], ticktext=["Other", "Landed"], range=[-0.2, 1.2], title=""
        )
        f.update_xaxes(title="Payload (kg)")
    return f.update_layout(
        template="plotly_white", font_size=16, margin=dict(l=25, r=30, t=58, b=28)
    )


if __name__ == "__main__":
    app.run(port=8137, debug=False)
