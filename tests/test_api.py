"""Integration tests for Flask web and REST API endpoints."""
import json


def test_home_route(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Car Price" in response.data


def test_api_health(client):
    response = client.get('/api/v1/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["status"] == "healthy"
    assert data["model_loaded"] is True


def test_api_info(client):
    response = client.get('/api/v1/info')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert "features" in data
    assert data["model_type"] == "RandomForestRegressor"


def test_api_predict_valid(client):
    payload = {
        "Year": 2016,
        "Present_Price": 9.54,
        "Kms_Driven": 43000,
        "Owner": 0,
        "Fuel_Type": "Diesel",
        "Seller_Type": "Dealer",
        "Transmission": "Manual"
    }
    response = client.post(
        '/api/v1/predict',
        data=json.dumps(payload),
        content_type='application/json'
    )
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["success"] is True
    assert "estimated_price_lakhs" in data
    assert data["estimated_price_lakhs"] > 0


def test_api_predict_invalid_data(client):
    payload = {
        "Year": 1800,  # Invalid year
        "Present_Price": 9.54,
        "Kms_Driven": 43000,
        "Owner": 0,
        "Fuel_Type": "Diesel",
        "Seller_Type": "Dealer",
        "Transmission": "Manual"
    }
    response = client.post(
        '/api/v1/predict',
        data=json.dumps(payload),
        content_type='application/json'
    )
    assert response.status_code == 422
    data = json.loads(response.data)
    assert data["success"] is False
    assert "validation_errors" in data
