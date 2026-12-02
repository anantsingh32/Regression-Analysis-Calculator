
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Regression Analysis Calculator",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# PROFESSIONAL CSS
# --------------------------------------------------

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.main-title {
    font-size: 2.2rem;
    font-weight: 800;
    margin-bottom: 5px;
}

.sub-title {
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Metric cards */

div[data-testid="stMetric"] {
    background-color: #f8fafc !important;
    border: 1px solid #cbd5e1 !important;
    padding: 18px !important;
    border-radius: 12px !important;
    color: #0f172a !important;
}

div[data-testid="stMetric"] * {
    color: #0f172a !important;
}

div[data-testid="stMetricLabel"] {
    color: #475569 !important;
}

div[data-testid="stMetricValue"] {
    color: #0f172a !important;
    font-weight: 750 !important;
}

/* Equations */

.equation {
    background: #f1f5f9;
    color: #0f172a !important;
    padding: 16px;
    border-radius: 10px;
    font-family: monospace;
    font-size: 16px;
    margin-top: 10px;
    border: 1px solid #cbd5e1;
}

/* Section headings */

h2, h3 {
    font-weight: 700 !important;
}

/* Info box */

div[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">📈 Regression Analysis & Prediction Calculator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Probability Distributions and Statistics | Course Code: 1BMATCS301'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

DEFAULT_X = [2, 3, 5, 6, 7, 8, 10, 11, 12, 14]
DEFAULT_Y = [45, 52, 42, 60, 50, 64, 55, 68, 58, 70]

with st.sidebar:

    st.header("📊 Project Information")

    st.write("**Project Title:**")
    st.write(
        "Regression Lines, Angle Between Regression Lines and Prediction"
    )

    st.write("**Department:** Mathematics")
    st.write("**College:** AMC Engineering College")
    st.write("**Course Code:** 1BMATCS301")

    st.divider()

    use_sample = st.toggle(
        "Load PBL sample dataset",
        value=True
    )

    st.caption(
        "Enter your own dataset or use the sample data from your college report."
    )


# --------------------------------------------------
# DATA INPUT
# --------------------------------------------------

st.header("1. Enter Dataset")

st.write(
    "Enter X and Y observations separated by commas."
)

if use_sample:
    default_x = ", ".join(map(str, DEFAULT_X))
    default_y = ", ".join(map(str, DEFAULT_Y))
else:
    default_x = ""
    default_y = ""

col1, col2 = st.columns(2)

with col1:

    x_text = st.text_area(
        "X Values (Independent Variable)",
        value=default_x,
        height=120,
        placeholder="2, 3, 5, 6, 7, 8"
    )

with col2:

    y_text = st.text_area(
        "Y Values (Dependent Variable)",
        value=default_y,
        height=120,
        placeholder="45, 52, 42, 60, 50, 64"
    )


# --------------------------------------------------
# INPUT VALIDATION
# --------------------------------------------------

def parse_values(raw):

    parts = [
        p.strip()
        for p in raw.replace("\n", ",").split(",")
        if p.strip()
    ]

    return np.array(
        [float(p) for p in parts],
        dtype=float
    )


try:

    x = parse_values(x_text)
    y = parse_values(y_text)

    if len(x) != len(y):
        st.error(
            "X and Y must contain the same number of observations."
        )
        st.stop()

    if len(x) < 3:
        st.error(
            "Please enter at least 3 observations."
        )
        st.stop()

    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        st.error("Please enter valid finite numbers.")
        st.stop()

    if np.var(x) == 0 or np.var(y) == 0:
        st.error(
            "X and Y must each contain more than one distinct value."
        )
        st.stop()

except ValueError:

    st.error(
        "Invalid input. Enter numerical values separated by commas."
    )
    st.stop()


# --------------------------------------------------
# STATISTICAL CALCULATIONS
# --------------------------------------------------

n = len(x)

x_bar = np.mean(x)
y_bar = np.mean(y)

Sxx = np.sum((x - x_bar) ** 2)
Syy = np.sum((y - y_bar) ** 2)
Sxy = np.sum((x - x_bar) * (y - y_bar))

# Regression coefficients

b_yx = Sxy / Sxx
b_xy = Sxy / Syy

# Correlation coefficient

r = Sxy / math.sqrt(Sxx * Syy)

r = max(-1.0, min(1.0, r))

# Regression equations

a_yx = y_bar - b_yx * x_bar
a_xy = x_bar - b_xy * y_bar

# Standard deviations

sigma_x = math.sqrt(Sxx / n)
sigma_y = math.sqrt(Syy / n)

# Coefficient of determination

r_squared = r ** 2

# Angle between regression lines

m1 = b_yx
m2 = 1 / b_xy

if abs(1 + m1 * m2) < 1e-12:
    angle = 90.0
else:
    angle = math.degrees(
        math.atan(
            abs((m2 - m1) / (1 + m1 * m2))
        )
    )

# Standard error of estimate

standard_error = math.sqrt(
    max(0, Syy * (1 - r_squared) / (n - 2))
)


# --------------------------------------------------
# SUCCESS MESSAGE
# --------------------------------------------------

st.success(
    f"Dataset loaded successfully! Total observations: {n}"
)


# --------------------------------------------------
# RESULTS DASHBOARD
# --------------------------------------------------

st.header("2. Statistical Results")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Correlation Coefficient",
    f"{r:.4f}"
)

c2.metric(
    "Angle Between Lines",
    f"{angle:.2f}°"
)

c3.metric(
    "R Squared",
    f"{r_squared:.4f}"
)

c4.metric(
    "Observations",
    str(n)
)


# --------------------------------------------------
# DESCRIPTIVE STATISTICS
# --------------------------------------------------

with st.expander("View Descriptive Statistics"):

    stats = pd.DataFrame({

        "Statistic": [
            "Mean",
            "Variance",
            "Standard Deviation"
        ],

        "X": [
            x_bar,
            sigma_x ** 2,
            sigma_x
        ],

        "Y": [
            y_bar,
            sigma_y ** 2,
            sigma_y
        ]

    })

    st.dataframe(
        stats,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# REGRESSION EQUATIONS
# --------------------------------------------------

st.header("3. Regression Equations")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Regression Line of Y on X")

    st.markdown(
        f'<div class="equation">'
        f'y = {a_yx:.4f} + {b_yx:.4f}x'
        f'</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Used to predict Y when X is known."
    )

with col2:

    st.subheader("Regression Line of X on Y")

    st.markdown(
        f'<div class="equation">'
        f'x = {a_xy:.4f} + {b_xy:.4f}y'
        f'</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Used to predict X when Y is known."
    )


# --------------------------------------------------
# PREDICTION CALCULATOR
# --------------------------------------------------

st.header("4. Prediction Calculator")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Predict Y from X")

    x_value = st.number_input(
        "Enter X Value",
        value=float(x_bar),
        format="%.4f",
        key="predict_y"
    )

    predicted_y = a_yx + b_yx * x_value

    st.metric(
        "Predicted Y",
        f"{predicted_y:.4f}"
    )

with col2:

    st.subheader("Predict X from Y")

    y_value = st.number_input(
        "Enter Y Value",
        value=float(y_bar),
        format="%.4f",
        key="predict_x"
    )

    predicted_x = a_xy + b_xy * y_value

    st.metric(
        "Predicted X",
        f"{predicted_x:.4f}"
    )


# --------------------------------------------------
# GRAPH
# --------------------------------------------------

st.header("5. Regression Graph")

x_line = np.linspace(
    np.min(x),
    np.max(x),
    200
)

y_line_1 = a_yx + b_yx * x_line

y_line_2 = (
    (x_line - a_xy) / b_xy
)

fig, ax = plt.subplots(figsize=(10, 5.5))

ax.scatter(
    x,
    y,
    s=65,
    label="Observed Data",
    zorder=3
)

ax.plot(
    x_line,
    y_line_1,
    linewidth=2.2,
    label="Regression Line of Y on X"
)

ax.plot(
    x_line,
    y_line_2,
    linewidth=2.2,
    linestyle="--",
    label="Regression Line of X on Y"
)

ax.scatter(
    [x_bar],
    [y_bar],
    marker="*",
    s=190,
    label="Mean Point",
    zorder=4
)

ax.set_xlabel("X Values")
ax.set_ylabel("Y Values")

ax.set_title(
    "Scatter Diagram with Regression Lines"
)

ax.grid(True, alpha=0.25)
ax.legend()

fig.tight_layout()

st.pyplot(
    fig,
    use_container_width=True
)

plt.close(fig)


# --------------------------------------------------
# OBSERVATION TABLE
# --------------------------------------------------

st.header("6. Observation Table")

data = pd.DataFrame({

    "X": x,
    "Y": y,
    "XY": x * y,
    "X²": x ** 2,
    "Y²": y ** 2

})

st.dataframe(
    data,
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# INTERPRETATION
# --------------------------------------------------

st.header("7. Interpretation")

if abs(r) < 0.1:
    strength = "Very Weak"

elif abs(r) < 0.4:
    strength = "Weak"

elif abs(r) < 0.7:
    strength = "Moderate"

else:
    strength = "Strong"

if r > 0:
    direction = "Positive"

elif r < 0:
    direction = "Negative"

else:
    direction = "Zero"

st.write(
    f"**Correlation:** {strength} {direction} Correlation"
)

st.write(
    f"**R²:** {r_squared * 100:.2f}% of variation in Y "
    "is explained by the regression model."
)

st.write(
    f"**Standard Error of Estimate:** {standard_error:.4f}"
)

st.info(
    "Always use the correct regression equation for prediction. "
    "Use Y on X to predict Y and X on Y to predict X. "
    "Interpolation is generally more reliable than extrapolation. "
    "Correlation does not prove causation."
)


# --------------------------------------------------
# FORMULAS
# --------------------------------------------------

with st.expander("View Mathematical Formulas"):

    st.latex(
        r"b_{yx} = \frac{S_{xy}}{S_{xx}}"
    )

    st.latex(
        r"b_{xy} = \frac{S_{xy}}{S_{yy}}"
    )

    st.latex(
        r"r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}"
    )

    st.latex(
        r"y-\bar{y}=b_{yx}(x-\bar{x})"
    )

    st.latex(
        r"x-\bar{x}=b_{xy}(y-\bar{y})"
    )

    st.latex(
        r"\tan\theta = "
        r"\left|\frac{m_2-m_1}{1+m_1m_2}\right|"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Academic PBL Project | Regression Lines, Angle Between "
    "Regression Lines and Prediction | AMC Engineering College"
)
