# Sales Forecasting (Store-Level)

This project trains a **weekly sales forecasting** model using Walmart-style store/date feature data.  
The main work is in the notebook `Sales_forecasting.ipynb`, and a small script `predict.py` demonstrates how to load the saved artifacts and generate a prediction.

## Project contents
- **`Sales_forecasting.ipynb`**: end-to-end workflow (load data → clean → EDA → train → evaluate → save artifacts)
- **`predict.py`**: example inference script that loads `model.pkl` and `scaler.pkl`
- **`model.pkl`**: trained model (Random Forest)
- **`scaler.pkl`**: fitted `StandardScaler` used for preprocessing inputs
- **`final_data.csv`**: cleaned/feature-engineered dataset exported by the notebook (generated)
- **`tools/strip_notebook.py`**: utility to remove notebook outputs before committing

## Requirements
Python 3.9+ recommended.

Install dependencies:

```bash
pip install -r requirements.txt
```

## Data
This notebook expects the following files in the project folder:
- `features.csv`
- `train.csv`

If you don’t want to commit the raw datasets, add them to `.gitignore` (recommended for large files).

## How to run
1. Open `Sales_forecasting.ipynb` in Jupyter/VS Code.
2. Run cells top-to-bottom.
3. The notebook will save:
   - `final_data.csv`
   - `model.pkl`
   - `scaler.pkl`

## Run a prediction
After generating `model.pkl` and `scaler.pkl`, run:

```bash
python predict.py
```

If you change the feature engineering in the notebook, make sure the input feature order in `predict.py` matches the model’s training columns.

## Making the notebook GitHub-friendly (recommended)
Before committing, strip execution outputs to keep the repo lightweight:

```bash
python tools/strip_notebook.py Sales_forecasting.ipynb
```

## Notes
- The model is trained on **store/date-level aggregated sales** (because `train.csv` is usually department-level).
- Metrics printed in the notebook can be used to compare models (MAE and R²).

