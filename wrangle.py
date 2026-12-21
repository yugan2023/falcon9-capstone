import pandas as pd

raw = pd.read_csv("api_f9.csv")
d = pd.read_csv("dataset_part_2.csv")
X = pd.read_csv("dataset_part_3.csv")
assert len(d) == len(X) == 90 and not d.FlightNumber.duplicated().any()
assert d.FlightNumber.eq(X.FlightNumber).all()
assert sorted(raw.date_utc.str[:10]) == sorted(d.Date)
# IBM already filled five payloads. Verify the imputation using the remaining 85.
mass = d.PayloadMass
mask = (mass - 6104.959411764706).abs() < 1e-6
observed = mass.mask(mask)
assert mask.sum() == 5 and (observed.fillna(observed.mean()) - mass).abs().max() < 1e-6
d["Class_check"] = d.Outcome.isin(["True ASDS", "True RTLS", "True Ocean"]).astype(int)
assert d.Class_check.eq(d.Class).all() and X.isna().sum().sum() == 0
print("Positive / total", d.Class.sum(), len(d))
print(
    "Mass fill (kg)", observed.mean(), "Missing landing pads", d.LandingPad.isna().sum()
)
print(d.groupby("Orbit").Class.agg(["sum", "size", "mean"]))
print(d.groupby(d.Date.str[:4]).Class.agg(["sum", "size", "mean"]))
print(d.groupby(d.FlightNumber > 45).Class.sum())
