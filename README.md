# Data Analysis - HNG Internship

My data analysis work from the [HNG Internship](https://hng.tech/) (HNG11, Data Analysis track, summer 2024): Python scripts, datasets, SQL and reports for the internship stages.

- 📖 Read the full article [here](https://medium.com/@meryrahou/from-data-novice-to-finalist-my-transformative-journey-in-hng11-f4ebfcc95545).
- 🏆 View my certificate below and [here](https://drive.google.com/file/d/1IqIDO3CI-PwFSSMGo3F61MpX9qOo_qRP/view?usp=sharing).
- 📢 I also shared my experience [on LinkedIn](https://www.linkedin.com/posts/meryrahou_hng11-dataanalysis-internship-activity-7237504785753542656-QTVX).

## About the Internship

The HNG Internship is a rigorous, fast-paced program focused on real-world technical tasks.
As a Data Analyst intern, I participated in multiple end-to-end data analysis projects.

## Certificate

![Certificate](./HNG%20Internship%2011_Meriem%20RAHOU_certificate-1.png)

## Tech stack

- **Python**: pandas, NumPy, Matplotlib, seaborn, scikit-learn, statsmodels, geopy (OpenCage geocoder), SQLAlchemy
- **SQL**: MySQL (dimensional model in Stage 5B, recruitment schema in Stage 8)
- **Spreadsheets / reports**: Excel, PDF reports, HTML articles

## Stages of the Internship

| Stage | Topic | In this repo |
|---|---|---|
| 0 | Titanic passenger data analysis: survival-rate patterns (pandas, NumPy, Matplotlib) | `Stage0/` (Titanic `train.csv`, `test.csv`, `gender_submission.csv`) |
| 1 | Outlier detection in election data using geospatial analysis | `Stage1/` |
| 2 | Flood prediction in Lagos from historical weather and rainfall data | `Stage2/` (+ `Report_RAHOU_Stage2.pdf`) |
| 3 | Keyword research for a marketing strategy | not in repo |
| 4 | Identifying undervalued companies with FINVIZ | not in repo |
| 5A | Economic variable correlation (Nigeria / USA) and a productivity model | `Stage5A/` |
| 5B | Dimensional model for a car repair shop's sales, in SQL | `Stage5B/` (final), `Stage5B-old/` (earlier attempt) |
| 6 | Keyword insights for Bingo game marketing | not in repo |
| 7 | Boilerplate articles (SaaS boilerplates, NestJS starter kit, NestJS logging) | `Stage7/` (HTML + PDF articles) |
| 8 | Population trends in Germany, the doctor deficit and its impact on Africa; recruitment database task | `Stage8/T2/`, `Stage8/T3/` |
| 9 | Building the MVP for Remote Bingo with the team | not in repo |

### Stage 1: Outlier Detection in Election Data
- `E1_Geocoding.py` geocodes polling units (`YOBE_crosschecked.csv` → `geocoded_data.csv`) with the OpenCage API.
- `E2_DefNeighbors.py` finds neighbouring polling units within a radius (→ `neighbors_5Radius.csv`).
- `E9_Outlier_Sort_Visualize.py` computes and plots outlier scores per party (APC, LP, NNPP, PDP) into `Stage1/Visual/` (plots and `outlier_scores.xlsx`).

### Stage 2: Flood Prediction in Lagos
- `Cleaning.py` (`Lagos_weather_dataset.csv` → `Dataset.csv`) → `AddingFlood.py` (→ `Updated.csv`) → `DeterminingThreshold.py` → `Predicting.py` (random-forest flood classifier).
- `tryingElse.py` fits an ARIMA forecast on `lagos_rain_data_2002_to_2024.csv` and writes the forecast plots and CSV in `Stage2/Visual/`.

### Stage 5A: Economic Variable Correlation and Productivity Model
- Merges Nigerian and US exchange-rate, inflation, money-supply (M1) and stock-index data, then runs a correlation analysis and a productivity model. Correlation matrix in `Stage5A/USA/Visuals/`.

### Stage 5B: Dimensional Model for Sales Analysis
- `Table_Creation.sql`, `Selects.sql` and `requests.sql` build and query a star schema (facts, customer, vehicle, parts, job, invoice, date, location) for a car repair shop.

## How to run

The scripts use paths relative to the repository root, so run them from there:

```bash
python -m venv venv && source venv/bin/activate
pip install pandas numpy matplotlib seaborn scikit-learn statsmodels geopy sqlalchemy mysql-connector-python openpyxl

# Stage 1 geocoding needs an OpenCage API key
export OPENCAGE_API_KEY=...
python Stage1/E1_Geocoding.py
python Stage1/E2_DefNeighbors.py
python Stage1/E9_Outlier_Sort_Visualize.py

# Stage 2
python Stage2/Cleaning.py
python Stage2/AddingFlood.py
python Stage2/DeterminingThreshold.py
python Stage2/Predicting.py
python Stage2/tryingElse.py
```

Notes:
- Running the Stage 1 and Stage 2 scripts overwrites the committed outputs (CSV files and plots) in place.
- `Stage1/E2_DefNeighbors.py` and `E9_Outlier_Sort_Visualize.py` work from the committed `geocoded_data.csv`, so you can skip the geocoding step (and the API key).
- `Stage2/Predicting.py` prints the classification report, then stops with a feature-name error on its final example prediction (the example row is not one-hot encoded like the training data).
- The Stage 5A scripts still point to `./Stage5/...` (the folder was later renamed to `Stage5A`); adjust the path before running them. With that fixed, `ProductivityModel.py`, `Step5.py`, `BaselineProd.py` and `CalcDevaluation.py` run; `MergingData.py` and `CorrelationAnalysis.py` no longer match the committed CSV columns.
- `Stage8/T2/sheetwork.py` reads `./Stage8/Data.xlsx`, but the workbook is `Stage8/T2/Data.xlsx`: change `file_path` to `Data.xlsx` and run it from `Stage8/T2/` (it writes its CSVs and plots to the current folder).
- The `Stage5B-old/Data/` loaders insert the CSVs into a local MySQL database (connection settings at the top of each file).
- The SQL in Stage 5B and Stage 8 was written for MySQL.

## Status

Internship work, June–August 2024. Archived; kept as a portfolio record.

## Skills Demonstrated
- Data wrangling and transformation
- Data visualization and interpretation
- Professional reporting and storytelling

## Conclusion
This journey has been an invaluable learning experience. I have refined my technical abilities, improved collaboration skills, and gained a deeper understanding of various industries, from finance to healthcare. The challenges faced throughout the internship have prepared me for future opportunities in data analysis.

## Acknowledgments
Special thanks to my mentors and teammates for their continuous support throughout this transformative journey.

![Team Starlight](./IMG-20240825-WA0062.jpg)
