import folium as F, pandas as pd, math
from folium.plugins import MarkerCluster, MousePosition

d = pd.read_csv("spacex_launch_geo.csv")


def base(loc, z):
    m = F.Map(location=loc, zoom_start=z, tiles="OpenStreetMap", control_scale=True)
    MousePosition().add_to(m)
    return m


def label(m, loc, v, dx, dy):
    F.Marker(
        loc,
        icon=F.DivIcon(
            icon_anchor=(-dx, -dy),
            html=f'<div style="width:max-content;background:white;padding:4px 7px;color:#083869;font:bold 17px Arial;border:1px solid #7091b3">{v}</div>',
        ),
    ).add_to(m)


m = base([33, -99], 4)
mc = MarkerCluster().add_to(m)
for _, r in d.iterrows():
    F.Marker(
        [r.Lat, r.Long], icon=F.Icon(color="blue" if r["class"] else "red")
    ).add_to(mc)
for k, g in d.groupby("Launch Site"):
    pos = g.iloc[0]
    dx, dy = {
        "VAFB SLC-4E": (15, -60),
        "CCAFS LC-40": (-165, 30),
        "CCAFS SLC-40": (-190, 66),
        "KSC LC-39A": (-130, -66),
    }[k]
    label(m, [pos.Lat, pos.Long], f"{k}   {g['class'].mean():.0%}", dx, dy)
m.save("us.html")
o = [28.563197, -80.576820]
for zoom, ctr, fn in [(14, [28.566, -80.578], "near"), (11, [28.584, -80.69], "far")]:
    m = base(ctr, zoom)
    for k, v, x, y in [
        ("Coast", [28.5631, -80.56807], 8, 14),
        ("Road", [28.5634, -80.57086], 1, -48),
        ("Rail", [28.5724, -80.58525], -40, 12),
        ("Titusville", [28.61105, -80.81028], -65, -45),
    ]:
        if (zoom == 11) != (k == "Titusville"):
            continue
        a, b, c, e = map(math.radians, o + v)
        dist = 12742 * math.asin(
            math.sqrt(
                math.sin((a - c) / 2) ** 2
                + math.cos(a) * math.cos(c) * math.sin((b - e) / 2) ** 2
            )
        )
        print(k, dist)
        F.PolyLine([o, v], weight=4, color="#0062b6").add_to(m)
        F.CircleMarker(v, radius=5, color="#cc4200").add_to(m)
        label(m, v, f"{k}  {dist:.2f} km", x, y)
    label(m, o, "SLC-40", -86, 3)
    m.save(fn + ".html")
# A single site has repeated coordinates. Expand the cluster to expose each flight.
z = d[d["Launch Site"] == "KSC LC-39A"]
m = base([z.Lat.iloc[0], z.Long.iloc[0]], 18)
mc = MarkerCluster(options={"maxClusterRadius": 75}).add_to(m)
for _, r in z.iterrows():
    F.Marker(
        [r.Lat, r.Long],
        icon=F.Icon(color="blue" if r["class"] else "red"),
        tooltip=str(r.Date) + " / " + str(r.Payload),
    ).add_to(mc)
m.save("records.html")
