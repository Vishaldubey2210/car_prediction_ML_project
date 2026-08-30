<div align="center">

  <h1>🚗 Car Price Prediction ML Engine & API</h1>
  <p><strong>Enterprise-Grade Machine Learning Web Service, REST API & CLI for Vehicle Valuation</strong></p>

  <p>
    <a href="https://github.com/Vishaldubey2210/car_prediction_ML_project/actions"><img src="https://img.shields.io/badge/CI-Passing-success?style=for-the-badge&logo=githubactions&logoColor=white" alt="CI"></a>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-Learn"></a>
    <a href="#-tech-stack"><img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"></a>
    <a href="#-docker-deployment"><img src="https://img.shields.io/badge/Docker-Enabled-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"></a>
    <a href="#-license"><img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="License"></a>
  </p>

  <br />

  <img src="assets/preview.png" alt="Car Price Predictor UI Preview" width="800" style="border-radius: 14px; box-shadow: 0 12px 35px rgba(0,0,0,0.4);" />

</div>

<br />

---

## 📌 Overview

**Car Price Predictor** is a production-ready Machine Learning application designed to estimate realistic market resale values of pre-owned vehicles. Leveraging a trained **Random Forest Regression** model, the system evaluates key depreciation factors—such as vehicle manufacturing age, showroom benchmark pricing, total odometer mileage, fuel efficiency mechanisms, transmission dynamics, seller types, and ownership history—to generate precise valuations with multi-currency breakdowns and depreciation analytics.

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    subgraph Client ["Client Interfaces"]
        UI["Modern Web UI (Glassmorphism + AJAX)"]
        API_Client["REST API Consumers / Mobile"]
        CLI_User["CLI Tool (Batch CSV / Terminal)"]
    end

    subgraph Service ["Flask Application Layer (Gunicorn)"]
        Router["HTTP Router & Middleware"]
        Swagger["Swagger UI Docs (/docs)"]
        Logger["Structured Logger & Latency Tracker"]
        Validator["Schema Validation & Sanitizer (schemas.py)"]
    end

    subgraph ML_Engine ["Machine Learning Inference Core"]
        Predictor["CarPricePredictor Service (predictor.py)"]
        Transform["Feature Transformer (Log Scale, OHE)"]
        Model[("Random Forest Regressor (.pkl)")]
    end

    UI --> Router
    API_Client --> Router
    CLI_User --> Predictor
    Router --> Swagger
    Router --> Logger
    Router --> Validator
    Validator --> Predictor
    Predictor --> Transform
    Transform --> Model
    Model --> Predictor
    Predictor --> Router
```

---

## ✨ Key Features

- **🤖 Tuned Random Forest Model**: High-accuracy ensemble regression model capturing non-linear depreciation curves.
- **⚡ Asynchronous Web UI**: Real-time AJAX valuation calculation with interactive currency conversion (₹ Lakhs, INR, USD $), depreciation rate tracking, and one-click clipboard copying.
- **🌐 RESTful API Endpoints**: Fully documented JSON endpoints (`/api/v1/predict`, `/api/v1/health`, `/api/v1/info`) with automated HTTP response codes.
- **📖 Interactive OpenAPI / Swagger Docs**: Explore and execute live API requests directly via `/docs`.
- **💻 Full-Featured CLI Tool**: Predict single valuations or batch process entire CSV datasets with a single command.
- **🛡️ Strict Input Schema Validation**: Comprehensive bounds verification, type checking, and human-readable validation errors.
- **🐳 Containerization**: Multi-stage Dockerfile and Docker Compose configuration with non-root security and healthcheck probes.
- **🧪 Comprehensive Pytest Suite**: Full test coverage for predictor services, schema boundaries, and REST API integration.
- **🔄 CI/CD Pipeline**: GitHub Actions workflow running automated linting, test suites, and compatibility checks.

---

## 🛠️ Tech Stack & Dependencies

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Language** | Python 3.10+ | Primary runtime environment |
| **Machine Learning** | `scikit-learn`, `numpy`, `pandas` | Feature engineering, matrix math, model inference |
| **Backend & API** | `Flask`, `Gunicorn` | Production WSGI web framework and server |
| **Documentation** | OpenAPI 3.0 / Swagger UI | Interactive API documentation |
| **Testing** | `pytest`, `pytest-cov`, `flake8` | Unit testing, integration tests, and PEP8 linting |
| **Containerization** | Docker, Docker Compose | Microservice packaging and deployment |

---

## 📂 Repository Structure

```
car_prediction_ML_project/
│
├── .github/
│   └── workflows/
│       └── ci.yml                      # Automated CI testing pipeline
├── assets/
│   └── preview.png                     # Application UI preview screenshot
├── templates/
│   └── index.html                      # Modern UI with AJAX & multi-currency stats
├── tests/
│   ├── conftest.py                     # Pytest fixtures and Flask test client
│   ├── test_api.py                     # API integration test suite
│   ├── test_predictor.py               # ML predictor unit tests
│   └── test_schemas.py                 # Input validation unit tests
│
├── Car_Prcie_Prediction.ipynb          # Jupyter Notebook (EDA & Model Training)
├── app.py                              # Flask application server & API routes
├── cli.py                              # Standalone CLI tool for single/batch prediction
├── docker-compose.yml                  # Docker Compose orchestration
├── Dockerfile                          # Multi-stage production container image
├── logger_config.py                    # Structured logging & latency middleware
├── Makefile                            # Developer task automation
├── openapi.yaml                        # OpenAPI 3.0 API specification
├── predictor.py                        # Modularized inference & preprocessing engine
├── pyproject.toml                      # Modern packaging & tool configurations
├── random_forest_regression_model.pkl  # Trained ML model weights
├── requirements.txt                    # Pinned package dependencies
├── schemas.py                          # Data validation and error schemas
└── README.md                           # Project documentation
```

---

## 🚀 Quickstart Guide

### 1. Clone & Navigate
```bash
git clone https://github.com/Vishaldubey2210/car_prediction_ML_project.git
cd car_prediction_ML_project
```

### 2. Environment Setup
```bash
# Create virtual environment
python -m venv .venv

# Activate environment (Windows)
.\.venv\Scripts\activate

# Activate environment (Linux/macOS)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run Application
```bash
python app.py
```
Visit `http://localhost:5000` in your web browser.

---

## 📡 REST API Reference

### 1. Health Probe
```http
GET /api/v1/health
```
```json
{
  "model_loaded": true,
  "service": "Car Price Prediction API",
  "status": "healthy",
  "timestamp": "2026-08-30T12:00:00Z",
  "version": "1.1.0"
}
```

### 2. Predict Valuation
```http
POST /api/v1/predict
Content-Type: application/json
```
**Request Body:**
```json
{
  "Year": 2018,
  "Present_Price": 9.54,
  "Kms_Driven": 43000,
  "Owner": 0,
  "Fuel_Type": "Diesel",
  "Seller_Type": "Dealer",
  "Transmission": "Manual"
}
```
**Response (200 OK):**
```json
{
  "car_age_years": 8,
  "depreciation_percentage": 24.0,
  "estimated_price_inr": 725000,
  "estimated_price_lakhs": 7.25,
  "success": true
}
```

---

## 💻 CLI Usage

### Single Vehicle Prediction
```bash
python cli.py predict --year 2018 --present-price 9.54 --kms 43000 --owner 0 --fuel Diesel --seller Dealer --transmission Manual
```

### Batch CSV Processing
```bash
python cli.py batch --input "car data.csv" --output predictions_output.csv
```

---

## 🐳 Docker Deployment

### Using Docker Compose
```bash
docker compose up -d --build
```

### Using Standard Docker
```bash
docker build -t car-price-predictor:latest .
docker run -p 5000:5000 car-price-predictor:latest
```

---

## 🧪 Testing & Quality Assurance

Run the complete test suite with verbose reporting:
```bash
pytest tests/ -v
```

Run code quality linting:
```bash
flake8 . --count --max-complexity=10 --max-line-length=127 --statistics --exclude=.ipynb_checkpoints,venv,.venv
```

---

## 📜 License

Distributed under the **MIT License**.

<div align="center">
  <sub>Engineered by <a href="https://github.com/Vishaldubey2210">Vishal Dubey</a></sub>
</div>