"""
Input Validation Schemas & Sanitizers
Defines validation boundaries, type conversions, and sanitization logic for vehicle inputs.
"""

from datetime import datetime
from typing import Dict, Any, Tuple, Optional, List


VALID_FUEL_TYPES = {"Petrol", "Diesel", "CNG"}
VALID_SELLER_TYPES = {"Dealer", "Individual"}
VALID_TRANSMISSIONS = {"Manual", "Automatic", "Mannual"}

MIN_YEAR = 1990
MAX_KMS = 2_000_000
MIN_PRESENT_PRICE = 0.1
MAX_PRESENT_PRICE = 500.0  # In Lakhs INR
VALID_OWNERS = {0, 1, 3}


class ValidationError(Exception):
    """Custom exception raised when payload validation fails."""
    def __init__(self, message: str, errors: Optional[List[str]] = None):
        super().__init__(message)
        self.errors = errors or [message]


def validate_and_clean_input(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validates and cleans input data dictionary.
    Returns sanitized dictionary with proper types.
    Raises ValidationError if any rule is violated.
    """
    errors: List[str] = []
    cleaned: Dict[str, Any] = {}

    current_year = datetime.now().year

    # 1. Year Validation
    if "Year" not in data or data["Year"] is None:
        errors.append("Field 'Year' is required.")
    else:
        try:
            year = int(data["Year"])
            if year < MIN_YEAR or year > current_year:
                errors.append(f"'Year' must be between {MIN_YEAR} and {current_year}. Got {year}.")
            else:
                cleaned["Year"] = year
        except (ValueError, TypeError):
            errors.append(f"'Year' must be a valid integer. Got '{data['Year']}'.")

    # 2. Present_Price Validation (in Lakhs)
    if "Present_Price" not in data or data["Present_Price"] is None:
        errors.append("Field 'Present_Price' is required.")
    else:
        try:
            price = float(data["Present_Price"])
            if price < MIN_PRESENT_PRICE or price > MAX_PRESENT_PRICE:
                errors.append(
                    f"'Present_Price' must be between ₹{MIN_PRESENT_PRICE} Lakhs and ₹{MAX_PRESENT_PRICE} Lakhs. Got {price}."
                )
            else:
                cleaned["Present_Price"] = round(price, 2)
        except (ValueError, TypeError):
            errors.append(f"'Present_Price' must be a valid number. Got '{data['Present_Price']}'.")

    # 3. Kms_Driven Validation
    if "Kms_Driven" not in data or data["Kms_Driven"] is None:
        errors.append("Field 'Kms_Driven' is required.")
    else:
        try:
            kms = int(data["Kms_Driven"])
            if kms < 0 or kms > MAX_KMS:
                errors.append(f"'Kms_Driven' must be between 0 and {MAX_KMS:,} km. Got {kms}.")
            else:
                cleaned["Kms_Driven"] = kms
        except (ValueError, TypeError):
            errors.append(f"'Kms_Driven' must be a valid non-negative integer. Got '{data['Kms_Driven']}'.")

    # 4. Owner Validation
    if "Owner" not in data or data["Owner"] is None:
        errors.append("Field 'Owner' is required.")
    else:
        try:
            owner = int(data["Owner"])
            if owner not in VALID_OWNERS:
                errors.append(f"'Owner' must be one of {sorted(list(VALID_OWNERS))}. Got {owner}.")
            else:
                cleaned["Owner"] = owner
        except (ValueError, TypeError):
            errors.append(f"'Owner' must be a valid integer. Got '{data['Owner']}'.")

    # 5. Fuel_Type Validation
    fuel_raw = str(data.get("Fuel_Type", "")).strip().capitalize()
    if not fuel_raw or fuel_raw not in VALID_FUEL_TYPES:
        errors.append(f"'Fuel_Type' must be one of {sorted(list(VALID_FUEL_TYPES))}. Got '{fuel_raw}'.")
    else:
        cleaned["Fuel_Type"] = fuel_raw

    # 6. Seller_Type Validation
    seller_raw = str(data.get("Seller_Type", "")).strip().capitalize()
    if not seller_raw or seller_raw not in VALID_SELLER_TYPES:
        errors.append(f"'Seller_Type' must be one of {sorted(list(VALID_SELLER_TYPES))}. Got '{seller_raw}'.")
    else:
        cleaned["Seller_Type"] = seller_raw

    # 7. Transmission Validation
    trans_raw = str(data.get("Transmission", "")).strip().capitalize()
    if not trans_raw or trans_raw not in VALID_TRANSMISSIONS:
        errors.append(f"'Transmission' must be one of ['Manual', 'Automatic']. Got '{trans_raw}'.")
    else:
        cleaned["Transmission"] = "Manual" if trans_raw in ["Manual", "Mannual"] else "Automatic"

    if errors:
        raise ValidationError(message="; ".join(errors), errors=errors)

    return cleaned
