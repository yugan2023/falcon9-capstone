"""Acquire the fixed course inputs and isolate Falcon 9 launch records."""

from pathlib import Path
import json
import pandas as pd
import requests

BASE = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/"


def load(name, relative):
    target = Path(name)
    if not target.exists():
        response = requests.get(BASE + relative, timeout=60)
        response.raise_for_status()
        target.write_bytes(response.content)
    return target


if __name__ == "__main__":
    # Snapshot of GET https://api.spacexdata.com/v4/launches/past
    records = json.loads(
        load("api.json", "datasets/API_call_spacex_api.json").read_bytes()
    )
    data = pd.json_normalize(records)
    single = data[
        (data.cores.str.len() == 1)
        & (data.payloads.str.len() == 1)
        & (data.date_utc < "2020-11-14")
    ]
    f9 = single[single.rocket == "5e9d0d95eda69973a809d1ec"].copy()
    f9["core_id"] = f9.cores.map(lambda a: a[0]["core"])
    f9["payload_id"] = f9.payloads.str[0]
    f9[["date_utc", "name", "core_id", "payload_id", "launchpad"]].to_csv(
        "api_f9.csv", index=False
    )
    print("Archived / single before cutoff / Falcon 9", len(data), len(single), len(f9))
    for name in [
        "dataset_part_2.csv",
        "dataset_part_3.csv",
        "spacex_launch_geo.csv",
        "spacex_launch_dash.csv",
    ]:
        load(name, "datasets/" + name)
    load("sql.csv", "labs/module_2/data/Spacex.csv")
