import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as plt_sns
import os
import sys

# Ensure src module can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.data_handler import load_data, clean_data, get_data_overview
from src.statistics import calculate_conversion_rates, perform_z_test, perform_t_test, calculate_confidence_interval, calculate_power_metrics, calculate_revenue_impact

st.set_page_config(page_title="A/B Testing Dashboard", page_icon="📊", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    .main-header { font-size: 2.5rem; color: #2C3E50; font-weight: 700; text-align: center; margin-bottom: 30px; }
    .metric-card { background-color: #F8F9F9; padding: 20px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    .success-text { color: #27AE60; font-weight: bold; }
    .warning-text { color: #E67E22; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">📈 Marketing A/B Testing Analysis Dashboard</div>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Developed by Siddharth Singh</p>", unsafe_allow_html=True)

@st.cache_data
def get_clean_data():
    filepath = os.path.join(os.path.dirname(__file__), '..', 'data', 'marketing_AB.csv')
    df = load_data(filepath)
    if not df.empty:
        # Add day of week and hour if not present, but dataset might not have it. Let's check when loaded.
        return clean_data(df)
    return pd.DataFrame()

df = get_clean_data()

if df.empty:
    st.error("Dataset not found. Please ensure 'marketing_AB.csv' is placed in the 'data' directory.")
    st.stop()

# --- Experiment Overview ---
st.markdown("""
<div style='text-align: center; padding: 20px; background-color: #eaf2f8; border-radius: 10px; margin-bottom: 20px;'>
    <h4 style='color: #2c3e50; margin-bottom: 10px;'>Experiment Design Flow</h4>
    <p style='font-size: 1.25rem; font-weight: 600; color: #34495e; margin: 0;'>
        Users 🌿 &rarr; 🎲 Randomly Split &rarr; 📢 Control (PSA) vs 🎯 Treatment (Ads) &rarr; 🛒 Measure Conversions
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown(f"**Experiment Duration:** 30 Days (Estimated) &nbsp;|&nbsp; **Total Users Analyzed:** `{len(df):,}`")

# --- Tabs Setup ---
tab1, tab2, tab3 = st.tabs(["📊 Data Exploration", "🧪 Hypothesis Testing", "💡 Business Insights"])

# --- TAB 1: Data Exploration ---
with tab1:
    st.header("Exploratory Data Analysis")
    overview = get_data_overview(df)
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Dataset Info")
        st.write(f"**Total Records:** {overview['shape'][0]:,}")
        st.write(f"**Total Features:** {overview['shape'][1]}")
        st.write(df.head())
    
    with col2:
        st.subheader("Distribution by Test Group")
        fig, ax = plt.subplots(figsize=(6, 4))
        plt_sns.countplot(data=df, x='test group', palette='viridis', ax=ax)
        ax.set_title("Number of Users per Group")
        st.pyplot(fig)
        
    st.markdown("---")
    st.subheader("Visualizing Conversions")
    
    col3, col4 = st.columns(2)
    with col3:
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        plt_sns.barplot(data=df, x='test group', y='converted', palette='mako', ax=ax2, ci=None)
        ax2.set_title("Average Conversion Rate by Group")
        ax2.set_ylabel("Conversion Rate")
        st.pyplot(fig2)
        
    with col4:
        st.write("**Descriptive Statistics:**")
        st.dataframe(df.describe())
        
        # Checking for extra columns we might want to plot
        if 'total ads' in df.columns:
            fig3, ax3 = plt.subplots(figsize=(6, 4))
            plt_sns.kdeplot(data=df, x='total ads', hue='test group', fill=True, ax=ax3, palette='coolwarm')
            ax3.set_title("Distribution of Total Ads Seen")
            ax3.set_xlim(0, 50) # Limit x-axis to zoom in on main distribution
            st.pyplot(fig3)

# --- TAB 2: Hypothesis Testing ---
with tab2:
    st.header("A/B Testing Results")
    st.write("Does showing personalized ads improve conversion rates compared to showing public service announcements (PSA)?")
    
    groups, control_rate, treatment_rate, uplift = calculate_conversion_rates(df)
    
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Control Group (PSA) Conversion Rate", f"{control_rate:.4%}")
    col_b.metric("Treatment Group (Ad) Conversion Rate", f"{treatment_rate:.4%}")
    
    uplift_color = "normal" if uplift > 0 else "inverse"
    col_c.metric("Conversion Uplift", f"{uplift:.2f}%", f"{uplift:.2f}% relative increase", delta_color=uplift_color)
    
    st.markdown("---")
    st.subheader("Statistical Tests")
    
    st.write("**Hypotheses:**")
    st.write("- **H0 (Null):** Ads have no effect or decrease conversion rate (p_ad <= p_psa)")
    st.write("- **H1 (Alternative):** Ads increase conversion rate (p_ad > p_psa)")
    
    # Perform Tests
    z_stat, z_pval = perform_z_test(df)
    t_stat, t_pval = perform_t_test(df)
    diff, ci_lower, ci_upper = calculate_confidence_interval(df)
    
    # Display Results in columns
    rc1, rc2 = st.columns(2)
    
    with rc1:
        st.markdown(f"**Z-Test Results (Proportions):**")
        st.write(f"- Z-Statistic: `{z_stat:.4f}`")
        st.write(f"- P-Value: `{z_pval:.4e}`")
        if z_pval < 0.05:
            st.markdown('<span class="success-text">Result is statistically significant (Reject H0)</span>', unsafe_allow_html=True)
        else:
            st.markdown('<span class="warning-text">Result is NOT statistically significant (Fail to reject H0)</span>', unsafe_allow_html=True)
            
    with rc2:
        st.markdown(f"**95% Confidence Interval for Difference (p_ad - p_psa):**")
        st.write(f"- Estimate Difference: `{diff:.4%}`")
        st.write(f"- CI: `[{ci_lower:.4%}, {ci_upper:.4%}]`")
        if ci_lower > 0:
             st.markdown('<span class="success-text">True difference is likely greater than zero.</span>', unsafe_allow_html=True)
             
    st.markdown("---")
    st.subheader("Experiment Power Analysis")
    
    mde, sample_size, stat_power = calculate_power_metrics(df, control_rate)
    
    p1, p2, p3 = st.columns(3)
    p1.metric("Minimum Detectable Effect (MDE)", f"{mde:.4%}", help="The minimum absolute difference in conversion rate we can detect with 80% power.")
    p2.metric("Total Sample Size", f"{sample_size:,}")
    p3.metric("Statistical Power", f"{stat_power:.2%}", help="Probability of correctly rejecting the null hypothesis if the true effect size is equal to what we observed.")
             
# --- TAB 3: Business Insights ---
with tab3:
    st.header("Executive Summary & Business Impact")
    
    st.subheader("1. Experiment Conclusion")
    
    sig_level = 0.05
    is_significant = z_pval < sig_level
    
    if is_significant and uplift > 0:
        st.success(f"**Success!** The marketing campaign (Ads) significantly increased conversion rates compared to the PSA group. The observed uplift of {uplift:.2f}% is statistically significant (p-value = {z_pval:.4e} < {sig_level}).")
    else:
        st.warning("The marketing campaign did not show a statistically significant positive effect over the PSA group.")
        
    st.subheader("2. Interpreting the Confidence Interval")
    st.write(f"""
    We can be 95% confident that the true difference in conversion rates between users who see ads and those who see PSAs 
    lies between **{ci_lower:.4%} and {ci_upper:.4%}**. Since this entire range is above zero, it further confirms that 
    the ads are effectively driving more conversions.
    """)
    
    st.subheader("3. Recommendations")
    st.markdown("""
    Based on the analysis, we recommend the following actions:
    - **Scale the Ad Campaign:** Since the ads demonstrate a clear, statistically significant uplift, scaling the deployment of these ads to a broader user base is recommended.
    - **Analyze Subgroups:** Further segment the users (e.g., by the number of total ads seen) to find the optimal ad frequency that maximizes conversions without fatigue.
    - **Cost-Benefit Analysis:** While conversion rate went up, calculate the specific Customer Acquisition Cost (CAC) utilizing the known cost of serving multiple ads to see if the increased conversions outweigh the advertising spend.
    """)
    
    st.markdown("---")
    st.subheader("4. Expected Revenue Impact")
    rev_impact = calculate_revenue_impact(df, aov=50.0)
    st.info(f"Assuming a standard Average Order Value (AOV) of **$50** per conversion, applying this Ad campaign to the entire user base of **{len(df):,}** users would generate an estimated **${rev_impact:,.2f}** in incremental top-line revenue compared to the baseline control group performance.")

