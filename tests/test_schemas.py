"""Unit tests for input schemas and validation logic."""
import pytest
from schemas import validate_and_clean_input, ValidationError


def test_valid_payload():
    payload = {
        "Year": "2017",
        "Present_Price": "6.87",
        "Kms_Driven": "42000",
        "Owner": "0",
        "Fuel_Type": "Petrol",
        "Seller_Type": "Dealer",
        "Transmission": "Manual",
    }
    cleaned = validate_and_clean_input(payload)
    assert cleaned["Year"] == 2017
    assert cleaned["Present_Price"] == 6.87
    assert cleaned["Kms_Driven"] == 42000
    assert cleaned["Owner"] == 0
    assert cleaned["Fuel_Type"] == "Petrol"
    assert cleaned["Seller_Type"] == "Dealer"
    assert cleaned["Transmission"] == "Manual"


def test_invalid_year():
    payload = {
        "Year": 1850,
        "Present_Price": 5.0,
        "Kms_Driven": 10000,
        "Owner": 0,
        "Fuel_Type": "Petrol",
        "Seller_Type": "Dealer",
        "Transmission": "Manual",
    }
    with pytest.raises(ValidationError) as exc:
        validate_and_clean_input(payload)
    assert "Year" in str(exc.value)


def test_invalid_fuel_type():
    payload = {
        "Year": 2018,
        "Present_Price": 5.0,
        "Kms_Driven": 10000,
        "Owner": 0,
        "Fuel_Type": "Hydrogen",
        "Seller_Type": "Dealer",
        "Transmission": "Manual",
    }
    with pytest.raises(ValidationError) as exc:
        validate_and_clean_input(payload)
    assert "Fuel_Type" in str(exc.value)
