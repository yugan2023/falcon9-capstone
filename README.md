# Predicting Falcon 9 first-stage landing success

Kaizhe Shu | IBM Applied Data Science Capstone

Can historical mission attributes help a competitor estimate the likelihood of a successful landing? This repository reproduces the historical course analysis. The label includes controlled ocean landings, so a positive prediction does not establish that a stage can be flown again.

## Reproduce the analysis

Use Python 3.12 in a fresh environment. Run these commands from the repository root. The first two scripts need internet access on the first run. The downloaded data stay local.

```sh
python -m pip install numpy==2.3.5 pandas==2.2.3 scikit-learn==1.6.1 scipy==1.15.3 matplotlib seaborn folium dash plotly requests beautifulsoup4 lxml
python collect.py
python scrape.py
python wrangle.py
python charts.py
python orbits.py
python sql.py
python sql_extra.py
python maps.py
python model.py
python dashapp.py
```

## Methods and data

- [SpaceX API](collect.py) reads [IBM’s frozen JSON response](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/API_call_spacex_api.json). Restricting the 107 entries to one core and one payload before November 14, 2020 leaves 94. The Falcon 9 rocket ID selects 90. The script exports the identifiers for checking against the prepared IBM files.
- [Web scraping](scrape.py) uses BeautifulSoup to check the first successful ground landing against [Wikipedia revision 1027686922](https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922). The analysis used stored HTML from [this public notebook output](https://github.com/thefledgedhurricane/SpaceX-IBM-Applied-Data-Science-Capstone/blob/master/Capstone%20WEEK%201-1%3A%20jupyter-labs-webscraping.ipynb) because the direct page was unavailable. No external notebook code is run.
- [Data checks](wrangle.py) verify date alignment, mean-filled payloads and the binary label in the prepared IBM tables. [EDA](charts.py) and [orbit scatterplots](orbits.py) use the 90-row cohort. The 83-feature matrix comes from the course.
- [SQLite](sql.py) and [additional queries](sql_extra.py) use [101 flights](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/labs/module_2/data/Spacex.csv). Mission delivery and booster landing are separate fields. Site rates count explicit landing successes divided by all records at that site.
- [Folium](maps.py) generates us.html, records.html, near.html and far.html. Open them online, expand the Kennedy cluster and hover over markers. Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Reference coordinates follow [this course exercise](https://github.com/thefledgedhurricane/SpaceX-IBM-Applied-Data-Science-Capstone/blob/master/Capstone%20WEEK%203-1%3A%20lab_jupyter_launch_site_location.ipynb). Lines measure selected points, not safety clearances.
- [Dash](dashapp.py) runs at http://127.0.0.1:8137. At full range, choose a site or all sites to see pie charts. Narrow the range to 2,000–5,500 kg for the booster scatterplot. The geographic and dashboard files each cover 56 launches.
- [Modeling](model.py) uses an 80/20 split with seed 2. Each 10-fold training search fits its scaler inside the pipeline. The tuning grid and confusion matrices are available in the script and console output.

## Results and limitations

| Model | Mean validation accuracy | Held-out accuracy |
| --- | ---: | ---: |
| Logistic regression | 83.39% | 83.33% |
| SVM | 82.14% | 83.33% |
| Decision tree | 86.25% | 66.67% |
| KNN | 84.82% | 83.33% |

Logistic regression produced 3 true negatives, 3 false positives, 0 false negatives and 12 true positives. Its simple linear form makes it a useful benchmark. Each test example moves accuracy by 5.56 percentage points. Before using it for pricing, test on later flights, remove information unavailable before launch and separate recoverable hardware from ocean landings. The historical price examples do not measure savings.
