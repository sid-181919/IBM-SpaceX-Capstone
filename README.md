# IBM Applied Data Science Capstone — SpaceX Falcon 9

This repository contains the completed project workflow for predicting Falcon 9 first-stage landing success.

## Files
1. Data collection and wrangling notebook
2. EDA and visualization notebook
3. EDA with SQL notebook
4. Folium map notebook
5. Predictive analysis/classification notebook
6. Dashboard preparation notebook
7. `Final_Dashboard.py` Plotly Dash application
8. `spacex.csv` dataset

## Main results
- 90 Falcon 9 records.
- Binary `Class` target for landing success.
- 18-record test set in the classification workflow.
- Decision Tree first-run test accuracy: 83.33%.
- Landing success improves with flight experience.
- Launch site and orbit show meaningful differences in landing outcomes.

## Run Dash
Install dependencies:
`pip install pandas plotly dash`
Then:
`python Final_Dashboard.py`

## Submission
Use the URL of this GitHub repository in the course assignment. Do not use a placeholder URL.
