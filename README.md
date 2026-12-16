# SpaceX Falcon 9 First-Stage Landing Prediction

**Author:** Youssef Wael Mahmoud
**Course:** IBM Data Science Professional Certificate, Applied Data Science Capstone

SpaceX prices a Falcon 9 launch at about $62 million, while other providers charge $165 million or more. Most of the saving comes from re-using the first stage. This project predicts whether the first stage will land, which helps estimate the cost of a launch.

## Results

| | |
|---|---|
| Launches analysed | 90 Falcon 9 launches (2010–2020) |
| Overall landing rate | 66.7% |
| Best launch site | KSC LC-39A: 10 of 13 landed (77%) |
| Best model | Decision tree: 87.7% validation accuracy |
| Test accuracy | 83.3% (15 of 18) for all four models |

The full findings are in [presentation/SpaceX_Capstone_Presentation.pdf](presentation/SpaceX_Capstone_Presentation.pdf).

## Project structure

```
notebooks/      Jupyter notebooks, in the order they were done
data/           CSV files produced by the notebooks
dashboard/      Plotly Dash app and its dataset
presentation/   Final report (PowerPoint and PDF)
```

| Step | Notebook |
|---|---|
| 1. Data collection (SpaceX API) | [jupyter-labs-spacex-data-collection-api-v2.ipynb](notebooks/jupyter-labs-spacex-data-collection-api-v2.ipynb) |
| 2. Data collection (web scraping) | [jupyter-labs-webscraping.ipynb](notebooks/jupyter-labs-webscraping.ipynb) |
| 3. Data wrangling | [labs-jupyter-spacex-Data wrangling-v2.ipynb](<notebooks/labs-jupyter-spacex-Data wrangling-v2.ipynb>) |
| 4. EDA with SQL | [jupyter-labs-eda-sql-coursera_sqllite.ipynb](notebooks/jupyter-labs-eda-sql-coursera_sqllite.ipynb) |
| 5. EDA with visualization | [jupyter-labs-eda-dataviz-v2.ipynb](notebooks/jupyter-labs-eda-dataviz-v2.ipynb) |
| 6. Interactive maps (Folium) | [lab-jupyter-launch-site-location-v2.ipynb](notebooks/lab-jupyter-launch-site-location-v2.ipynb) |
| 7. Dashboard (Plotly Dash) | [dashboard/spacex_dash_app.py](dashboard/spacex_dash_app.py) |
| 8. Classification models | [SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb](notebooks/SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb) |

## How to run

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (on macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

- **Notebooks:** open them in Jupyter or VS Code and run the cells from the top.
- **Dashboard:** `cd dashboard`, then `python spacex_dash_app.py`, then open http://127.0.0.1:8050

## Note on library versions

The notebooks run on scikit-learn 1.10, which no longer accepts two options from the original course code, so they were removed:
- `penalty` in the logistic regression grid (L2 is the default, so the model is the same)
- `'auto'` in the decision tree's `max_features`
