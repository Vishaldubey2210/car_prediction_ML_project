"""Unit tests for the CarPricePredictor inference service."""
import pytest
import numpy as np


def test_predictor_model_loaded(predictor_instance):
    assert predictor_instance.is_loaded is True
    assert predictor_instance.model is not None


def test_calculate_car_age(predictor_instance):
    age = predictor_instance.calculate_car_age(2018)
    assert age >= 0
    # Future year edge case
    future_age = predictor_instance.calculate_car_age(2050)
    assert future_age == 0


def test_encode_fuel_type(predictor_instance):
    assert predictor_instance.encode_fuel_type("Petrol") == (0, 1)
    assert predictor_instance.encode_fuel_type("Diesel") == (1, 0)
    assert predictor_instance.encode_fuel_type("CNG") == (0, 0)


def test_encode_seller_type(predictor_instance):
    assert predictor_instance.encode_seller_type("Individual") == 1
    assert predictor_instance.encode_seller_type("Dealer") == 0


def test_encode_transmission(predictor_instance):
    assert predictor_instance.encode_transmission("Manual") == 1
    assert predictor_instance.encode_transmission("Mannual") == 1
    assert predictor_instance.encode_transmission("Automatic") == 0


def test_prepare_features_shape(predictor_instance):
    features = predictor_instance.prepare_features(
        present_price=5.59,
        kms_driven=27000,
        owner=0,
        year=2014,
        fuel_type="Petrol",
        seller_type="Dealer",
        transmission="Manual",
    )
    assert isinstance(features, np.ndarray)
    assert features.shape == (1, 8)


def test_prediction_output_structure(predictor_instance):
    res = predictor_instance.predict(
        present_price=9.85,
        kms_driven=6900,
        owner=0,
        year=2018,
        fuel_type="Diesel",
        seller_type="Dealer",
        transmission="Manual",
    )
    assert "success" in res
    assert "estimated_price_lakhs" in res
    assert "estimated_price_inr" in res
    assert "depreciation_percentage" in res
    assert "car_age_years" in res
    assert res["estimated_price_lakhs"] > 0
