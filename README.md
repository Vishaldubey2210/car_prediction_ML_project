<div align="center">

  <h1>🚗 Car Price Prediction ML Web Application</h1>
  <p><strong>A Full-Stack Machine Learning Web App for Used Car Resale Valuation</strong></p>

  <p>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-Learn"></a>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"></a>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5"></a>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3"></a>
    <a href="#-license"><img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="License"></a>
  </p>

  <br />

  <img src="assets/preview.png" alt="Car Price Predictor UI Preview" width="800" style="border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.3);" />

</div>

<br />

---

## 📌 Overview

**Car Price Predictor** is an end-to-end Machine Learning web application designed to calculate accurate resale valuations of pre-owned vehicles. Using historical market sales data, the system evaluates multiple parameters—such as vehicle age, original showroom price, odometer reading, fuel type, transmission mechanism, seller category, and owner count—to predict estimated selling prices in Lakhs (INR).

---

## ✨ Key Features

- **🤖 Machine Learning Engine**: Built using a tuned **Random Forest Regressor** trained on real vehicle sales records.
- **🎨 Glassmorphism Dark UI**: Futuristic, responsive user interface featuring vibrant gradient accents, glowing interactive elements, and intuitive input controls.
- **⚡ High-Performance Flask Backend**: Lightweight, fast Python REST endpoints handling data transformation, feature scaling, and real-time inference.
- **🛡️ Robust Input Handling**: Clean validation for categorical one-hot encoding (Petrol, Diesel, CNG) and error handling.
- **📱 Fully Responsive Layout**: Seamless experience across Desktop, Tablet, and Mobile devices.

---

## 🛠️ Tech Stack & Dependencies

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.10+ | Core programming environment |
| **ML Libraries** | `scikit-learn`, `pandas`, `numpy`, `scipy` | Data preprocessing, feature engineering & model inference |
| **Web Backend** | `Flask`, `Werkzeug` | Application routing and server-side prediction rendering |
| **Frontend** | HTML5, CSS3 Glassmorphism, FontAwesome 6 | Responsive UI styling, iconography, & Google Typography |
| **Model Storage** | `pickle` / `joblib` | Model serialization & deployment loading |

---

## 📊 Dataset & Feature Breakdown

The predictive model processes **8 key features** to determine vehicle market value:

| Parameter | Type | Description | Example Input |
| :--- | :--- | :--- | :--- |
| **Purchase Year** | Numerical | Year the vehicle was originally purchased | `2018` |
| **Present Price** | Numerical | Original ex-showroom price (in Lakhs INR) | `9.54` |
| **Kilometers Driven** | Numerical | Total mileage logged by vehicle | `45000` |
| **Previous Owners** | Categorical/Numerical | Number of prior registered owners | `0` |
| **Fuel Type** | Categorical | `Petrol`, `Diesel`, or `CNG` | `Petrol` |
| **Seller Type** | Categorical | `Dealer` or `Individual` | `Dealer` |
| **Transmission** | Categorical | `Manual` or `Automatic` | `Manual` |

---

## 📂 Repository Structure

```
car_prediction_ML_project/
│
├── assets/
│   └── preview.png                     # Application UI preview image
│
├── Car_Prcie_Prediction.ipynb          # Jupyter Notebook (EDA, Feature Selection & Training)
├── app.py                              # Flask Web Server & Inference Pipeline
├── car data.csv                        # Raw dataset
├── random_forest_regression_model.pkl  # Pre-trained ML Random Forest model file
├── requirements.txt                    # Project package dependencies
├── templates/
│   └── index.html                      # Glassmorphism frontend UI template
└── README.md                           # Comprehensive documentation
```

---

## 🚀 Quickstart Guide

### Prerequisites
Make sure you have **Python 3.10+** installed on your system.

### 1. Clone the Repository
```bash
git clone https://github.com/Vishaldubey2210/car_prediction_ML_project.git
cd car_prediction_ML_project
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python app.py
```

### 4. Launch in Browser
Open your browser and navigate to:
```
http://127.0.0.1:5000/
```

---

## 📈 ML Pipeline & Model Training Summary

1. **Data Cleaning & Exploratory Data Analysis**: Evaluated missing values, feature distributions, and correlations.
2. **Feature Engineering**: Converted `Year` into vehicle age (`Current_Year - Purchase_Year`) and transformed `Kms_Driven` using natural logarithmic scale (`np.log`).
3. **One-Hot Encoding**: Converted categorical variables (`Fuel_Type`, `Seller_Type`, `Transmission`) into binary dummy vectors (`drop_first=True`).
4. **Model Selection & Tuning**: Evaluated multiple algorithms (Linear Regression, Decision Trees, Random Forest). Selected **Random Forest Regressor** optimized via `RandomizedSearchCV`.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/Vishaldubey2210/car_prediction_ML_project/issues).

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

<div align="center">
  <sub>Developed with ❤️ by <a href="https://github.com/Vishaldubey2210">Vishal Dubey</a></sub>
</div>