"""Pytest fixtures for Car Price Prediction tests."""
import pytest
from app import app
from predictor import CarPricePredictor


@pytest.fixture
def client():
    """Provides a Flask test client with testing mode enabled."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture
def predictor_instance():
    """Provides a CarPricePredictor instance."""
    return CarPricePredictor()
