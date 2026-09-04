# Student Performance Evaluation

A small student-performance project with:

- A Streamlit app that predicts a performance score from study habits.
- A Jupyter notebook for data exploration, visualization, model training, and model export.

## Project Files

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit prediction dashboard |
| `notebook.ipynb` | Data analysis and model-training workflow |
| `student_habits_performance.csv` | Input dataset used by the notebook |
| `best_model.pkl` | Trained model loaded by the Streamlit app |

## Requirements

Use Python 3.9 or newer. Install the packages used by the app and notebook:

```bash
python -m pip install streamlit numpy joblib pandas matplotlib seaborn scikit-learn jupyter
```

On Windows, use `py` instead of `python` if that is the Python command configured on your machine:

```powershell
py -m pip install streamlit numpy joblib pandas matplotlib seaborn scikit-learn jupyter
```

## Setup

1. Open a terminal in this folder:

	```powershell
	cd E:\WORK\Student\Student_Performance_Evaluation
	```

2. Optional but recommended: create and activate a virtual environment:

	```powershell
	py -m venv .venv
	.\.venv\Scripts\Activate.ps1
	```

3. Install the required packages using the command above.

## Run the Streamlit App

Make sure the terminal is in the `Student_Performance_Evaluation` folder, then run:

```bash
python -m streamlit run app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`. Open that URL in a browser, select the student inputs, and click **Predict Performance**.

The app expects `best_model.pkl` to remain in the same folder as `app.py`.

## Run the Notebook

Start Jupyter from the project folder:

```bash
jupyter notebook notebook.ipynb
```

Alternatively, open `notebook.ipynb` in VS Code and select the Python environment where the packages above are installed. Run the cells from top to bottom. The notebook reads `student_habits_performance.csv` using a relative path, so it should be run with this project folder as the working directory.

## Troubleshooting

- **`ModuleNotFoundError`**: activate the virtual environment and repeat the package installation command.
- **`FileNotFoundError` for `best_model.pkl` or the CSV**: change to the `Student_Performance_Evaluation` folder before running the app or notebook.
- **PowerShell blocks environment activation**: run `Set-ExecutionPolicy -Scope Process Bypass` in the current terminal, then activate `.venv` again.