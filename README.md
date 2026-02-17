# 🚀 Car Price Predictor

## 🔍 Predicting Used Car Prices Using Machine Learning

This project applies **Linear Regression** to predict the selling price of used cars based on multiple features such as year, kilometers driven, fuel type, and company. By understanding the key factors influencing car price, we build a predictive model that helps estimate fair pricing for second-hand vehicles.

---

## 📌 Table of Contents

- [📂 Project Overview](#-project-overview)
- [📊 Dataset Information](#-dataset-information)
- [📈 Exploratory Data Analysis (EDA)](#-exploratory-data-analysis-eda)
- [⚙️ Data Preprocessing](#-data-preprocessing)
- [🤖 Model Development](#-model-development)
- [📝 Model Evaluation](#-model-evaluation)
- [🔚 Conclusion](#-conclusion)

---

## 📂 Project Overview

🔹 **Goal:** Predict used car prices using vehicle-related features.  
🔹 **Algorithm Used:** Linear Regression  
🔹 **Dataset:** `Cleaned_Car_data.csv`  
🔹 **Libraries Used:** Pandas, NumPy, Scikit-Learn, Matplotlib, Seaborn  

Predictive pricing models are essential for **used car dealers**, **market analysis**, and **buying/selling platforms**. This project demonstrates how machine learning can help estimate car values accurately.

---

## 📊 Dataset Information

| Feature | Description |
|---------|-------------|
| **Year** | Year of manufacturing |
| **Company** | Car brand / manufacturer |
| **Fuel Type** | Petrol, Diesel, etc. |
| **Kms Driven** | Distance traveled by the car |
| **Price** | Selling price (Target Variable) |

---

## 📈 Exploratory Data Analysis (EDA)

Before building the model, we analyze the data to uncover patterns and relationships.

### 🔢 Visualization Ranking

1. **Year vs Price Swarm Plot** – Shows how car price varies with year of manufacture  
2. **Company Price Boxplot** – Compares price distributions across brands  
3. **Fuel Type Price Boxplot** – Price variation by fuel type  
4. **Kms Driven vs Price Scatter Plot** – Observes relationship between kilometers driven and price  
5. **Evaluation Curve** – Residual/error distribution of the final model

---

## 📌 Visual Outputs

- ![Year vs Price](https://github.com/krupalgohil/Linear-Regression-Project/blob/main/visuals/year_with_price_swarnplot.png)
- ![Company Price Boxplot](https://github.com/krupalgohil/Linear-Regression-Project/blob/main/visuals/company_price_boxplot.png)
- ![Fuel Type Price Boxplot](https://github.com/krupalgohil/Linear-Regression-Project/blob/main/visuals/fuel-type_price_boxplot.png)
- ![Kms Driven vs Price](https://github.com/krupalgohil/Linear-Regression-Project/blob/main/visuals/kms_driven_price_relplot.png)
- ![Evaluation Curve](https://github.com/krupalgohil/Linear-Regression-Project/blob/main/visuals/Evaluation-curve.png)

---

## ⚙️ Data Preprocessing

Before training the model, the following steps were performed:

🔹 **Handling Missing Values** – Clean and format the dataset  
🔹 **Encoding Categorical Features** – One-Hot Encoding  
🔹 **Feature Scaling** – StandardScaler  
🔹 **Train-Test Split** – 80% Training / 20% Testing  

---

## 🤖 Model Development

We implemented **Linear Regression** using the Scikit-Learn library.

Steps:

1. Data Splitting  
2. Encoding Categorical Variables  
3. Feature Scaling  
4. Model Training  
5. Saving Model (`car_price_model.pkl`)

---

## 📝 Model Evaluation

**Performance Metrics Used:**

- **R² Score** – Amount of variance explained  
- **MAE (Mean Absolute Error)** – Average absolute error  
- **RMSE (Root Mean Squared Error)** – Strong penalty for large errors  

**Final Performance:**  
- **R² ≈ 0.86** → Strong predictive performance  
- Residuals show balanced distribution → Low bias

---

## 🔚 Conclusion

### Insights Gained

- Newer cars tend to have higher prices.  
- Certain companies maintain higher market values.  
- Fuel type influences price.  
- Cars with more kilometers driven generally sell for less.  
- The Linear Regression model provides reliable price prediction for used cars.

This project demonstrates how regression models can be used effectively for **pricing recommendations and market insights** in the automotive domain.
