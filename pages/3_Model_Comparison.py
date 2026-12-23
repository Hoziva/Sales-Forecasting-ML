
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Model Comparison",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Machine Learning Model Comparison")
st.write("Compare the performance of four trained forecasting models.")

data = {
    "Model": [
        "Original Linear Regression",
        "Original Random Forest",
        "Improved Linear Regression",
        "Improved Random Forest"
    ],
    "MAE": [
        12531.070579,
        14452.336395,
        11775.892821,
        13318.525262
    ],
    "RMSE": [
        0, 0, 21358.886996, 21672.114981
    ],
    "R2 Score": [
        0.061466,
        -0.086773,
        0.184908,
        0.160826
    ]
}

df = pd.DataFrame(data)

st.subheader("Model Performance Table")
st.dataframe(
    df.style.format({
        "MAE": "£{:,.2f}",
        "RMSE": "£{:,.2f}",
        "R2 Score": "{:.4f}"
    }),
    use_container_width=True
)

st.subheader("MAE Comparison")

fig1 = px.bar(
    df,
    x="Model",
    y="MAE",
    color="Model",
    title="Mean Absolute Error (Lower is Better)",
    text_auto=".2f"
)

st.plotly_chart(fig1, use_container_width=True)

st.subheader("R² Score Comparison")

fig2 = px.bar(
    df,
    x="Model",
    y="R2 Score",
    color="Model",
    title="R² Score (Higher is Better)",
    text_auto=".3f"
)

fig2.add_hline(y=0, line_dash="dash")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("🏆 Best Performing Model")

best = df.loc[df["MAE"].idxmin()]

st.success(
    f"Best model: {best['Model']}"
)

col1, col2 = st.columns(2)

col1.metric("Best MAE", f"£{best['MAE']:,.2f}")
col2.metric("R² Score", f"{best['R2 Score']:.4f}")

st.info(
    "Improved Linear Regression achieved the lowest MAE and highest R² "
    "among the four tested models. However, its R² score is still relatively "
    "low, so the forecasts should be treated as estimates rather than "
    "high-confidence predictions."
)

st.caption(
    "Note: These metrics are the evaluation results from the original notebook. "
    "RMSE values for the original models were not supplied, so they are shown as 0 "
    "only as placeholders."
)
