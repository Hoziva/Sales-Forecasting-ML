
import streamlit as st

st.set_page_config(
    page_title="About Project",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ About the Project")

st.markdown("""
## Online Retail Sales Forecasting

### Project Overview

This project uses Machine Learning to analyze historical
online retail sales data and predict future daily revenue.

### Objectives
- Analyze historical retail sales.
- Identify sales trends and patterns.
- Build predictive Machine Learning models.
- Compare model performance.
- Forecast future sales revenue.

### Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib

### Machine Learning Algorithms

1. Linear Regression
2. Random Forest Regression

### Dataset

Online Retail Transaction Dataset.

The dataset contains transaction details such as:
- Invoice Number
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

### Best Performing Model

Improved Linear Regression achieved:

- MAE: £11,775.89
- RMSE: £21,358.89
- R² Score: 0.1849

### Project Conclusion

The project demonstrates how historical retail
transaction data can be processed and used for
sales forecasting.

The improved Linear Regression model performed
best among the four tested models. However,
predictions should be treated as estimates because
the model has limited explanatory performance.
""")

st.divider()

st.caption("Developed as a Machine Learning Internship Project.")
