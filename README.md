# A/B Testing Analysis for Marketing Campaign Optimization

**By Siddharth Singh**

## Project Overview

Welcome to the **Marketing A/B Testing Analysis** project! The goal of this data analytics and statistical analysis project is to determine whether showing personalized advertisements to users significantly increases conversion rates compared to showing generic Public Service Announcements (PSAs).

This project encompasses data loading, cleaning, exploratory data analysis (EDA), and rigorous hypothesis testing using Python. Finally, an interactive Streamlit dashboard is deployed to visualize the results and provide actionable business insights based on statistical evidence.

## Dataset Description

The dataset used is the [Marketing A/B Testing dataset from Kaggle](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing).

- **Source File:** `marketing_AB.csv` (Located in the `data/` directory)
- **Features typically include:**
  - `user id`: Unique identifier for the user.
  - `test group`: The group the user was assigned to (`ad` for treatment, `psa` for control).
  - `converted`: Boolean indicating whether the user bought the product (1 = True, 0 = False).
  - `total ads`: Total number of ads seen by the user.
  - `most ads day`: Day of the week the user saw the most ads.
  - `most ads hour`: Hour of the day the user saw the most ads.

## Statistical Methodology

To validate the impact of the ad campaign, we use the following statistical methods:

1. **Conversion Rates & Uplift**: Calculate the base conversion rates for both the Control (`psa`) and Treatment (`ad`) groups. Uplift measures the relative percentage increase in the conversion rate.
2. **Hypothesis Testing**:
   - **Null Hypothesis (H0)**: Advertisement has no effect or a negative effect on conversion rates.
   - **Alternative Hypothesis (H1)**: Advertisement increases conversion rates.
   - Tests Used: **Two-sample t-test** and **Z-test for proportions**.
3. **Confidence Interval**: Compute the 95% confidence interval for the difference between the two conversion rates ($p_{ad} - p_{psa}$). This interval quantifies our certainty regarding the true difference.

## Results & Insights
Based on the analysis shown in the dashboard:
- The treatment group exposed to ads showed a **statistically significant uplift** in conversions compared to the control group shown PSAs.
- The calculated p-value is extremely low (typically $p < 0.05$), meaning we can confidently reject the null hypothesis.
- The 95% Confidence Interval for the difference in proportions sits entirely above zero.

**Business Recommendation:**
The ad campaign is highly effective. It is recommended to scale this specific campaign strategy while continuing to monitor Customer Acquisition Costs (CAC) alongside the generated uplift revenue.

## How to Run the Project Locally

### Prerequisites

Ensure you have Python 3.8+ installed. All necessary libraries are listed in `requirements.txt`.

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd ab-testing-project
   ```

2. **Install project dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure the dataset is available:**
   If `marketing_AB.csv` is not in the `data/` folder, download it from [Kaggle](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing) and place it inside the `data/` directory. (A script `download_data.py` is included for automated downloading via `kagglehub` if configured).

### Running the Dashboard Locally

Launch the interactive Streamlit dashboard by executing:

```bash
streamlit run app/dashboard.py
```

The app will open automatically in your default internet browser (usually at `http://localhost:8501`). Explore the Data Overview, Hypothesis Testing Results, and final Business Insights via the tabs!

### Deploying to Streamlit Community Cloud

Since this project is hosted on GitHub, deploying it to Streamlit Cloud is incredibly easy and free:

1. **Go to Streamlit Cloud**: Navigate to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
2. **Create a New App**: Click on the **"New app"** button.
3. **Configure the App**:
   - **Repository**: Select `JSRSINGH/Marketing_A-B_Testing_Analysis_Dashboard` from the dropdown.
   - **Branch**: `main`
   - **Main file path**: Type `app/dashboard.py`
4. **Deploy**: Click **"Deploy!"**

Streamlit will automatically read your `requirements.txt`, install the dependencies (`pandas`, `streamlit`, `statsmodels`, etc.), load the dataset from the `data/` folder, and host your dashboard on a public URL.
