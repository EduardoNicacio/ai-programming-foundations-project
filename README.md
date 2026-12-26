# NYC Short-Term Rental Data Workflow

## Project Description

This project is a reproducible data workflow for New York City short-term rental listings. It loads the raw Airbnb listings file, cleans it with documented functions driven by `config.yaml`, explores nightly prices across boroughs and room types, and saves three figures. It trains no machine learning models; it builds the reusable foundation for later AI projects.

## What I Built

- `data_workflow.ipynb` — notebook with data loading, cleaning functions, exploratory analysis functions, three figures and a written summary
- `config.yaml` — every threshold and path used by the notebook and the tests
- `main.py` — runs the notebook from a fresh kernel, then runs the data checks
- `tests/test_data.py` — data checks on the cleaned file
- `figures/` — the three figures saved by the notebook
- `module_summary.pdf` — written report
- `notes.md` — completion checklist

## Dataset

New York City Airbnb Open Data: <https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data>

The raw file is `AB_NYC_2019.csv`, stored in the repository root next to the notebook.

## How to Run the Project

### Install dependencies

Requires Python 3.12+ (tested on 3.13)

```bash
pip install -r requirements.txt
```

### Open and run the notebook

```bash
jupyter notebook data_workflow.ipynb
```

Then run all cells from top to bottom (Kernel > Restart Kernel and Run All Cells).

### Run everything from the command line

```bash
python main.py
```

`main.py` executes `data_workflow.ipynb` in a fresh kernel and then runs `pytest`.

### Regenerate the dependency list

```bash
pip freeze > requirements.txt
```
