# 📊 Online Retail Sales Forecasting Using Machine Learning

## Project Overview

This project is a Machine Learning-based web application developed to analyze historical online retail sales data and forecast future daily sales revenue.

The application provides an interactive dashboard, future sales predictions, and performance comparisons between different Machine Learning models.

## 🚀 Features

- **Sales Dashboard:** Interactive visualization of revenue, transactions, quantities sold, and customer statistics.
- **Sales Prediction:** Forecast future daily sales revenue for up to 30 days.
- **Model Comparison:** Compare four Machine Learning models using MAE, RMSE, and R² Score.
- **About Project:** Information about the project, dataset, and technologies.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib
- OpenPyXL

## 📂 Project Structure

```text
Sales_Forecasting/
│
├── app.py
├── requirements.txt
├── README.md
│
├── dataset/
│   └── Online Retail.xlsx
│
├── models/
│   └── retail_sales_prediction_model.pkl
│
└── pages/
    ├── 2_Sales_Prediction.py
    ├── 3_Model_Comparison.py
    └── 4_About_Project.py
```

## 📈 Machine Learning Models

Four models were developed and evaluated:

1. Original Linear Regression
2. Original Random Forest Regression
3. Improved Linear Regression
4. Improved Random Forest Regression

### Model Evaluation Results

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Original Linear Regression | 12,531.07 | Not provided | 0.0615 |
| Original Random Forest | 14,452.34 | Not provided | -0.0868 |
| Improved Linear Regression | 11,775.89 | 21,358.89 | 0.1849 |
| Improved Random Forest | 13,318.53 | 21,672.11 | 0.1608 |

**Best Performing Model:** Improved Linear Regression.

The improved Linear Regression model achieved the lowest MAE and highest R² score among the four tested models.

*Note: The model has limited predictive performance, so forecasts should be treated as estimates rather than guaranteed results.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Sales-Forecasting-ML.git
```

### 2. Navigate to the project folder

```bash
cd Sales-Forecasting-ML
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Dataset

The project uses the Online Retail transaction dataset.

It contains information such as:

- Invoice Number
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

The dataset is cleaned and transformed into daily sales records before model training and forecasting.

## 🔮 Future Improvements

- Improve forecasting accuracy.
- Explore advanced time-series forecasting algorithms.
- Add interactive filters and advanced analytics.
- Integrate real-time sales data.

## 👨‍💻 Project Information

**Project Title:** Online Retail Sales Forecasting Using Machine Learning

**Domain:** Data Science and Machine Learning

**Application:** Interactive Streamlit Web Application

**Purpose:** Academic / Internship Project

---

⭐ If you find this project interesting, feel free to explore the repository!