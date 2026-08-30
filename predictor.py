"""
Car Price Prediction Service
Provides robust loading, feature engineering, and inference for the trained Random Forest model.
"""

import os
import pickle
import numpy as np
from datetime import datetime
from typing import Dict, Any, Tuple, Optional


class CarPricePredictor:
    """Encapsulates the ML model inference and feature preprocessing."""

    def __init__(self, model_path: str = "random_forest_regression_model.pkl"):
        self.model_path = model_path
        self.model = None
        self.is_loaded = False
        self.load_model()

    def load_model(self) -> None:
        """Loads the serialized model from disk."""
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model file not found at path: {self.model_path}")
        with open(self.model_path, "rb") as f:
            self.model = pickle.load(f)
        self.is_loaded = True

    def calculate_car_age(self, year: int) -> int:
        """Computes car age from manufacturing year."""
        current_year = datetime.now().year
        age = current_year - year
        return max(0, age)

    def encode_fuel_type(self, fuel_type: str) -> Tuple[int, int]:
        """
        One-hot encodes fuel type.
        Returns: (Fuel_Type_Diesel, Fuel_Type_Petrol)
        """
        normalized = str(fuel_type).strip().capitalize()
        if normalized == "Diesel":
            return (1, 0)
        elif normalized == "Petrol":
            return (0, 1)
        else:  # CNG or other
            return (0, 0)

    def encode_seller_type(self, seller_type: str) -> int:
        """Encodes seller type: 1 for Individual, 0 for Dealer."""
        normalized = str(seller_type).strip().capitalize()
        return 1 if normalized == "Individual" else 0

    def encode_transmission(self, transmission: str) -> int:
        """Encodes transmission: 1 for Manual, 0 for Automatic."""
        normalized = str(transmission).strip().capitalize()
        return 1 if normalized in ["Mannual", "Manual"] else 0

    def prepare_features(
        self,
        present_price: float,
        kms_driven: int,
        owner: int,
        year: int,
        fuel_type: str,
        seller_type: str,
        transmission: str,
    ) -> np.ndarray:
        """Transforms raw input variables into feature vector expected by the model."""
        kms_log = float(np.log(kms_driven)) if kms_driven > 0 else 0.0
        car_age = self.calculate_car_age(year)
        fuel_diesel, fuel_petrol = self.encode_fuel_type(fuel_type)
        seller_ind = self.encode_seller_type(seller_type)
        trans_manual = self.encode_transmission(transmission)

        feature_vector = np.array(
            [[
                present_price,
                kms_log,
                owner,
                car_age,
                fuel_diesel,
                fuel_petrol,
                seller_ind,
                trans_manual,
            ]],
            dtype=float,
        )
        return feature_vector

    def predict(
        self,
        present_price: float,
        kms_driven: int,
        owner: int,
        year: int,
        fuel_type: str,
        seller_type: str,
        transmission: str,
    ) -> Dict[str, Any]:
        """
        Executes prediction and returns valuation metadata.
        """
        if not self.is_loaded or self.model is None:
            self.load_model()

        features = self.prepare_features(
            present_price=present_price,
            kms_driven=kms_driven,
            owner=owner,
            year=year,
            fuel_type=fuel_type,
            seller_type=seller_type,
            transmission=transmission,
        )

        raw_pred = float(self.model.predict(features)[0])
        estimated_price_lakhs = round(raw_pred, 2)
        is_valid_valuation = estimated_price_lakhs > 0

        estimated_price_inr = int(estimated_price_lakhs * 100000) if is_valid_valuation else 0
        depreciation_percentage = (
            round(((present_price - estimated_price_lakhs) / present_price) * 100, 1)
            if present_price > 0 and is_valid_valuation
            else 0.0
        )

        return {
            "success": is_valid_valuation,
            "estimated_price_lakhs": max(0.0, estimated_price_lakhs),
            "estimated_price_inr": max(0, estimated_price_inr),
            "depreciation_percentage": max(0.0, depreciation_percentage),
            "car_age_years": self.calculate_car_age(year),
            "features_used": {
                "present_price": present_price,
                "kms_driven": kms_driven,
                "owner": owner,
                "year": year,
                "fuel_type": fuel_type,
                "seller_type": seller_type,
                "transmission": transmission,
            },
        }


# Singleton instance for application reuse
predictor = CarPricePredictor()
