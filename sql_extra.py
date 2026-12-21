import sqlite3, pandas as pd

db = sqlite3.connect(":memory:")
pd.read_csv("sql.csv").to_sql("launches", db, index=False)
queries = [
    """SELECT Launch_Site AS site, COUNT(*) AS n,
SUM(Landing_Outcome LIKE 'Success%') AS landed,
ROUND(100.0*SUM(Landing_Outcome LIKE 'Success%')/COUNT(*),1) AS pct
FROM launches GROUP BY site ORDER BY pct DESC""",
    """SELECT TRIM(Landing_Outcome) AS outcome, COUNT(*) AS n
FROM launches WHERE Date BETWEEN '2010-06-04' AND '2017-03-20'
GROUP BY 1 ORDER BY n DESC""",
    """SELECT Date, Booster_Version, Launch_Site FROM launches
WHERE Date LIKE '2015-%' AND Landing_Outcome='Failure (drone ship)'""",
    """SELECT Booster_Version FROM launches
WHERE Landing_Outcome='Success (drone ship)' AND PAYLOAD_MASS__KG_>4000 AND PAYLOAD_MASS__KG_<6000""",
    """SELECT Booster_Version, Date FROM launches WHERE PAYLOAD_MASS__KG_=(SELECT MAX(PAYLOAD_MASS__KG_) FROM launches)""",
    """SELECT Date,Launch_Site,Payload FROM launches WHERE Launch_Site LIKE 'CCA%' ORDER BY Date LIMIT 5""",
    """SELECT substr(Date,1,4) AS year, COUNT(*) AS n, SUM(Landing_Outcome LIKE 'Success%') AS landed FROM launches WHERE Date>='2015-01-01' GROUP BY 1""",
]
for q in queries:
    print(pd.read_sql(q, db).to_string(index=False))
