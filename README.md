# Sales Forecasting Project

## Objective
Forecast future sales using historical data and generate business-friendly insights.

## Files
- data/sample_sales.csv
- src/data_preprocessing.py
- src/train_forecast.py
- src/visualize.py
- notebook/project_workflow.ipynb
- requirements.txt

## Run
pip install -r requirements.txt
python src/train_forecast.py

The script:
1. Loads sales data
2. Cleans data
3. Creates time features
4. Trains a forecasting model
5. Evaluates performance
6. Generates forecast plots
