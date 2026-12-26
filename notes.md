# Completion checklist

This checklist maps every criterion of `docs/4. Rubric.md` to the evidence in this repository.

## Notebook, Code and Repository

- [x] Notebook Execution — Notebook runs top-to-bottom without errors; all cells execute successfully.
  — `data_workflow.ipynb` executed from a fresh kernel with `python -m nbconvert --to notebook --execute --inplace data_workflow.ipynb` (0 error outputs); `python main.py` repeats this run and exits 0.
- [x] Data Ingestion — Dataset loads correctly using Pandas; first rows are displayed; CSV with at least 200 rows and 5 columns; recommended dataset.
  — `data_workflow.ipynb` section 2: `pd.read_csv(paths["raw_csv"])`, `raw_df.head()`, shape `(48895, 16)`; New York City Airbnb Open Data (recommended dataset list in `docs/3. Instructions.md`).
- [x] Data Cleaning Functions — At least two cleaning functions defined and used; each includes a clear docstring.
  — `data_workflow.ipynb` section 3: `filter_price_range`, `filter_nyc_bounds`, `parse_review_dates`, `fill_missing_reviews_per_month`, `drop_personal_identifiers`; each has a docstring, returns a copy, logs row counts before and after, and is applied in the same section.
- [x] Exploratory Analysis Function — At least one EDA function defined and used.
  — `data_workflow.ipynb` section 4: `summarize_numeric`, `price_by_group`, `removal_rate_by_borough`, `correlation_with_price`, each defined and applied with output.
- [x] Visualizations — At least three visualizations using Matplotlib/Seaborn; each has a title and labeled axes.
  — `data_workflow.ipynb` section 5: Figure 1 histogram (`figures/figure_1.png`), Figure 2 boxplot (`figures/figure_2.png`), Figure 3 bar chart (`figures/figure_3.png`); each sets a title and x/y axis labels with units.
- [x] Reproducibility — A correct `requirements.txt` created using `pip freeze` is included.
  — `requirements.txt` generated with `pip freeze`, `; sys_platform == "win32"` added to the Windows-only `pywinpty` line; installs cleanly in a fresh Python 3.13 virtual environment.
- [ ] Cleaning Justification — `module_summary.pdf` explains why each cleaning step was necessary and which data issues it addressed.
  — pending report build.
- [ ] Visualization Interpretation — `module_summary.pdf` explains what each of the three plots was designed to show and gives a brief, accurate interpretation, referring to the figures by number.
  — pending report build.
- [ ] Summary & Interpretation — `module_summary.pdf` includes a final summary of insights, patterns, assumptions and limitations in complete sentences.
  — pending report build.
- [ ] Bias Awareness — `module_summary.pdf` (Responsible Practice section) explains where cleaning or data handling could introduce bias or misleading results, and what was done or would be done next.
  — pending report build.
- [x] Notebook Organization — Clear markdown section headings; runs top to bottom; first Markdown cell gives name, dataset, and 2–3 sentence description; ends with a Markdown summary in complete sentences.
  — `data_workflow.ipynb`: first cell (name, dataset link, three-sentence description), sections 1–5 with markdown headings, last cell `## 6. Summary and Interpretation`.
- [x] Code Readability & Docstrings — Readable naming conventions; every function has a docstring.
  — `data_workflow.ipynb`: snake_case function names, all 9 functions have docstrings; `main.py`, `tests/test_data.py` and `report/build_report.py` follow the same rule.
- [x] README Quality — README explains what the project does, how to install dependencies and how to run the code; includes a 2–4 sentence project description, dataset name and link, `pip install -r requirements.txt`, how to open and run `data_workflow.ipynb`; no explanations or citations.
  — `README.md`.
- [x] Git/GitHub Usage — Multiple commits and at least one additional branch beyond `main`; repository named `ai-programming-foundations-project`.
  — branch `develop` with one commit per step, merged into `main` with `--no-ff`, annotated tag `1.0.0`; remote `origin` is `https://github.com/EduardoNicacio/ai-programming-foundations-project`.
- [x] Workflow Completeness — Submission resembles a professional, reusable data workflow appropriate as a foundation for ML/DL projects.
  — `config.yaml` holds every threshold, `main.py` is a single entry point, `tests/test_data.py` validates the cleaned data, `notes.md` documents completion.

## Written Report

- [ ] Written Report Structure — `module_summary.pdf` has clear headings and all required sections in order, written in complete sentences.
  — pending report build.
- [ ] Citations and References — APA 7 in-text citations and References section; cites the required article plus at least one other peer-reviewed source.
  — pending report build.
- [ ] Future Integration Reflections — 3 to 6 sentences answering all three questions, specific to this workflow and dataset.
  — pending report build.
