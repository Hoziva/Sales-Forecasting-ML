
import streamlit as st
import pandas as pd
import numpy as np
import joblib
from datetime import timedelta

st.set_page_config(
    page_title="Sales Prediction",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Future Sales Prediction")
st.write("Predict future daily revenue using the trained Machine Learning model.")

@st.cache_resource
def load_model():
    return joblib.load("models/retail_sales_prediction_model.pkl")

@st.cache_data
def load_data():
    df = pd.read_excel("dataset/Online Retail.xlsx")

    df = df.drop_duplicates()
    df = df.dropna(subset=["Description", "CustomerID"])
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    df["Date"] = pd.to_datetime(df["InvoiceDate"]).dt.normalize()

    daily = df.groupby("Date")["Revenue"].sum().reset_index()
    daily = daily.rename(columns={"Revenue": "Total_Revenue"})

    dates = pd.date_range(daily["Date"].min(), daily["Date"].max(), freq="D")

    daily = (
        daily.set_index("Date")
        .reindex(dates, fill_value=0)
        .rename_axis("Date")
        .reset_index()
    )

    return daily

try:
    model = load_model()
    daily = load_data()

    st.success("Model and dataset loaded successfully!")

    days = st.slider(
        "Select number of days to forecast",
        min_value=1,
        max_value=30,
        value=7
    )

    if st.button("Generate Sales Forecast"):

        history = daily["Total_Revenue"].astype(float).tolist()
        predictions = []

        last_date = daily["Date"].max()

        for i in range(days):

            next_date = last_date + timedelta(days=i + 1)
            dow = next_date.dayofweek

            features = pd.DataFrame([{
                "Year": next_date.year,
                "Month": next_date.month,
                "Day": next_date.day,
                "DayOfWeek": dow,
                "IsWeekend": int(dow >= 5),
                "Previous_Day_Revenue": history[-1],
                "Revenue_2_Days_Ago": history[-2],
                "Revenue_3_Days_Ago": history[-3],
                "Revenue_7_Days_Ago": history[-7],
                "Revenue_14_Days_Ago": history[-14],
                "Rolling_7_Day_Average": np.mean(history[-7:]),
                "Rolling_14_Day_Average": np.mean(history[-14:]),
                "Rolling_30_Day_Average": np.mean(history[-30:])
            }])

            prediction = float(model.predict(features)[0])
            prediction = max(0, prediction)

            predictions.append(prediction)
            history.append(prediction)

        forecast = pd.DataFrame({
            "Date": [
                last_date + timedelta(days=i + 1)
                for i in range(days)
            ],
            "Predicted Revenue (£)": predictions
        })

        st.subheader("Forecast Results")

        total = sum(predictions)
        average = np.mean(predictions)

        col1, col2 = st.columns(2)

        col1.metric("Total Forecast Revenue", f"£{total:,.2f}")
        col2.metric("Average Daily Revenue", f"£{average:,.2f}")

        st.line_chart(
            forecast.set_index("Date")["Predicted Revenue (£)"]
        )

        st.dataframe(forecast, use_container_width=True)

        csv = forecast.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Forecast CSV",
            data=csv,
            file_name="sales_forecast.csv",
            mime="text/csv"
        )

    st.info(
        "Note: These are experimental forecasts. "
        "Actual sales may differ from predicted values."
    )

except Exception as e:
    st.error(f"Error: {e}")
