# 🚀 SpaceX Falcon 9 First-Stage Landing Prediction

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.10-F7931E?logo=scikitlearn&logoColor=white)
![Plotly Dash](https://img.shields.io/badge/Plotly-Dash-3F4F75?logo=plotly&logoColor=white)
![Folium](https://img.shields.io/badge/Folium-Maps-77B829?logo=leaflet&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-SQL-003B57?logo=sqlite&logoColor=white)

Can we predict whether a Falcon 9 first stage will land? This project collects SpaceX launch data, explores it with SQL, charts, maps and a dashboard, and trains machine learning models to predict the landing outcome.

**Author:** Youssef Wael Mahmoud ([@Youssefwael45](https://github.com/Youssefwael45))<br>
**Course:** IBM Data Science Professional Certificate, Applied Data Science Capstone

📄 **[Read the full presentation (PDF)](<presentation/Data Science Capstone Project Report.pdf>)**

[![Presentation cover](images/cover.png)](<presentation/Data Science Capstone Project Report.pdf>)

---

## Contents

- [Why it matters](#why-it-matters)
- [Key results](#key-results)
- [Highlights](#highlights)
- [Workflow](#workflow)
- [Project structure](#project-structure)
- [How to run](#how-to-run)
- [Notes](#notes)

## Why it matters

SpaceX prices a Falcon 9 launch at about **$62 million**, while other providers charge **$165 million or more**. Most of the saving comes from re-using the first stage. If we can predict whether the first stage will land, we can estimate the cost of a launch, which helps a competitor bid against SpaceX.

## Key results

| Metric | Result |
|---|---|
| Launches analysed | 90 Falcon 9 launches (2010–2020) |
| Overall landing rate | 66.7% |
| Best launch site | KSC LC-39A: 10 of 13 landed (77%) |
| Most reliable orbits | SSO (100%, 5 launches) and VLEO (86%, 14 launches) |
| Best model | Decision tree: 87.7% validation accuracy |
| Test accuracy | 83.3% (15 of 18) for all four models |

**Main findings**

- Landing success grew with experience: **0% in 2010–2013**, then **84–90% in 2019–2020**.
- Newer boosters land far more often: v1.0 and v1.1 rarely landed, while FT and B5 usually did.
- All launch sites are close to the coast, roads and railways, and far from cities.
- The test set has only 18 launches, so all four models tie at 83.3%. More data, or repeated cross-validation, would separate them.

## Highlights

GitHub can't display the interactive maps and the dashboard inside the notebooks, so here are screenshots.

<table>
  <tr>
    <td width="50%"><b>Success rate by year</b><br><img src="images/yearly_trend.png" alt="Line chart of landing success rate by year, rising from 0% in 2010 to 84% in 2020"></td>
    <td width="50%"><b>Success rate by orbit</b><br><img src="images/orbit_success.png" alt="Bar chart of landing success rate for each orbit type"></td>
  </tr>
  <tr>
    <td><b>Launch outcomes at KSC LC-39A (Folium)</b><br><img src="images/map_outcomes.png" alt="Map with green markers for landed launches and red markers for failed ones"></td>
    <td><b>Distances from CCAFS SLC-40 (Folium)</b><br><img src="images/map_proximity.png" alt="Map with lines from the launch site to the nearest coastline, highway and railway"></td>
  </tr>
  <tr>
    <td><b>Interactive dashboard (Plotly Dash)</b><br><img src="images/dashboard.png" alt="Dashboard with a launch site dropdown, a pie chart of successes and a payload scatter plot"></td>
    <td><b>Model accuracy</b><br><img src="images/model_accuracy.png" alt="Bar chart comparing validation and test accuracy for four models"></td>
  </tr>
</table>

## Workflow

```mermaid
flowchart LR
    A[SpaceX API] --> C[Data wrangling]
    B[Wikipedia scraping] --> C
    C --> D[EDA: SQL]
    C --> E[EDA: charts]
    C --> F[Folium maps]
    C --> G[Dash dashboard]
    E --> H[Feature engineering]
    H --> I[Model training and tuning]
    I --> J[Best model]
```

| Step | What was done | Notebook |
|---|---|---|
| 1 | Data collection from the SpaceX REST API | [data-collection-api](notebooks/jupyter-labs-spacex-data-collection-api-v2.ipynb) |
| 2 | Data collection by web scraping Wikipedia | [webscraping](notebooks/jupyter-labs-webscraping.ipynb) |
| 3 | Data wrangling and the landing label (`Class`) | [data-wrangling](<notebooks/labs-jupyter-spacex-Data wrangling-v2.ipynb>) |
| 4 | Exploratory analysis with SQL | [eda-sql](notebooks/jupyter-labs-eda-sql-coursera_sqllite.ipynb) |
| 5 | Exploratory analysis with charts and feature engineering | [eda-dataviz](notebooks/jupyter-labs-eda-dataviz-v2.ipynb) |
| 6 | Interactive maps of the launch sites | [launch-site-location](notebooks/lab-jupyter-launch-site-location-v2.ipynb) |
| 7 | Interactive dashboard | [spacex_dash_app.py](dashboard/spacex_dash_app.py) |
| 8 | Classification: logistic regression, SVM, decision tree, KNN | [ml-prediction](notebooks/SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb) |

## Project structure

```
falcon9-landing-ml/
├── notebooks/       Jupyter notebooks (steps 1–6 and 8)
├── data/            CSV files produced by the notebooks
├── dashboard/       Plotly Dash app and its dataset
├── presentation/    Final report (PowerPoint and PDF)
├── images/          Screenshots used in this README
└── requirements.txt
```

## How to run

```bash
git clone https://github.com/Youssefwael45/falcon9-landing-ml.git
cd falcon9-landing-ml
python -m venv .venv
.venv\Scripts\activate            # on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

- **Notebooks:** open them in Jupyter or VS Code and run the cells from the top.
- **Dashboard:** run the commands below, then open http://127.0.0.1:8050

  ```bash
  cd dashboard
  python spacex_dash_app.py
  ```

## Notes

The notebooks run on scikit-learn 1.10, which no longer accepts two options from the original course code, so they were removed:

- `penalty` in the logistic regression grid (L2 is the default, so the model is the same)
- `'auto'` in the decision tree's `max_features`

**Data sources:** the [SpaceX REST API](https://github.com/r-spacex/SpaceX-API) and the Wikipedia page [List of Falcon 9 and Falcon Heavy launches](https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches), via datasets provided by the IBM course.
