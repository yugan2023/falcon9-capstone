import sqlite3, pandas as pd

c = sqlite3.connect(":memory:")
pd.read_csv("sql.csv").to_sql("launches", c, index=False)
q = [
    "SELECT Launch_Site AS site, COUNT(*) AS launches FROM launches GROUP BY Launch_Site ORDER BY launches DESC",
    "SELECT SUM(PAYLOAD_MASS__KG_) AS NASA_CRS_kg FROM launches WHERE Customer='NASA (CRS)'",
    "SELECT ROUND(AVG(PAYLOAD_MASS__KG_),2) AS v11_mean_kg FROM launches WHERE Booster_Version LIKE 'F9 v1.1%'",
    "SELECT MIN(Date) AS first_ground_landing FROM launches WHERE Landing_Outcome='Success (ground pad)'",
    "SELECT TRIM(Mission_Outcome) AS mission, COUNT(*) AS n FROM launches GROUP BY 1 ORDER BY n DESC",
    "SELECT CASE WHEN Landing_Outcome LIKE 'Success%' THEN 'Success' WHEN Landing_Outcome LIKE 'Failure%' THEN 'Failure' ELSE 'Other' END AS landing, COUNT(*) AS n FROM launches GROUP BY 1 ORDER BY n DESC",
]
for i, query in enumerate(q):
    z = pd.read_sql(query, c)
    print(z)
    open(str(i) + ".html", "w").write(
        """<meta charset=utf-8><style>body{margin:0}main{color:#173657;background:#f4f7fb;font:21px/1.3 Menlo;padding:16px}table{border-collapse:collapse;width:100%;font:22px Arial;text-align:left;margin-top:14px}th,td{padding:8px 12px;text-align:left}th{background:#184e88;color:white}td{background:white;border-bottom:1px solid #b5c7df}</style><main>"""
        + query
        + z.to_html(index=False, border=0)
        + "</main>"
    )
