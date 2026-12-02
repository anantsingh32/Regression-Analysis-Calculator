# Regression Analysis & Prediction Calculator

A Streamlit calculator based on the PBL topic **Regression Lines, Angle Between Regression Lines and Prediction** for Probability Distributions and Statistics (1BMATCS301).

## Features
- Enter paired X and Y observations
- Calculate means, variances, standard deviations
- Calculate both regression equations
- Calculate Karl Pearson's correlation coefficient and angle between regression lines
- Predict Y from X and X from Y
- Plot observed data and both regression lines
- View the observation table and interpretation

## Run locally (Windows)

1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open PowerShell in the project folder.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

6. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

7. Start the app:

   ```powershell
   python -m streamlit run app.py
   ```

8. Open the local URL shown in the terminal, usually http://localhost:8501.

## Deploy on Streamlit Community Cloud

1. Push `app.py`, `requirements.txt`, and `README.md` to a GitHub repository.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Select **Create app**.
4. Choose your repository, branch (`main`), and main file (`app.py`).
5. Select **Deploy**. Streamlit will install dependencies and publish the app.

## Sample data

The default sample dataset is the 10-student study-hours and marks example used in the PBL report.

## Academic note

The calculator uses the regression coefficients and prediction equations described in the report. The angle is calculated geometrically from the slopes of the two regression lines when both are represented on the same X-Y axes.
