"""
Car Price Predictor CLI Tool
Allows running single vehicle valuation predictions or batch processing CSV datasets directly from terminal.
"""

import argparse
import sys
import os
import csv
from predictor import predictor
from schemas import validate_and_clean_input, ValidationError


def run_single_prediction(args):
    """Executes single vehicle valuation."""
    payload = {
        "Year": args.year,
        "Present_Price": args.present_price,
        "Kms_Driven": args.kms,
        "Owner": args.owner,
        "Fuel_Type": args.fuel,
        "Seller_Type": args.seller,
        "Transmission": args.transmission,
    }

    try:
        cleaned = validate_and_clean_input(payload)
        result = predictor.predict(
            present_price=cleaned["Present_Price"],
            kms_driven=cleaned["Kms_Driven"],
            owner=cleaned["Owner"],
            year=cleaned["Year"],
            fuel_type=cleaned["Fuel_Type"],
            seller_type=cleaned["Seller_Type"],
            transmission=cleaned["Transmission"],
        )

        print("\n" + "=" * 50)
        print("          CAR VALUATION PREDICTION REPORT")
        print("=" * 50)
        print(f" Estimated Selling Price : ₹{result['estimated_price_lakhs']} Lakhs")
        print(f" Estimated INR Value     : ₹{result['estimated_price_inr']:,}")
        print(f" Depreciation Rate       : {result['depreciation_percentage']}%")
        print(f" Vehicle Age             : {result['car_age_years']} Years")
        print("=" * 50 + "\n")
    except ValidationError as ve:
        print(f"\n[Error] Input Validation Failed:\n  - {'; '.join(ve.errors)}\n", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n[Error] Prediction Failed: {str(e)}\n", file=sys.stderr)
        sys.exit(1)


def run_batch_prediction(args):
    """Runs predictions on an entire CSV file."""
    if not os.path.exists(args.input):
        print(f"[Error] Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    print(f"Processing batch predictions from '{args.input}' -> '{args.output}'...")
    processed_count = 0

    with open(args.input, mode="r", encoding="utf-8") as infile, \
         open(args.output, mode="w", newline="", encoding="utf-8") as outfile:
        
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames + ["Predicted_Price_Lakhs", "Estimated_INR"]
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            try:
                # Map CSV column names to schema
                payload = {
                    "Year": row.get("Year"),
                    "Present_Price": row.get("Present_Price"),
                    "Kms_Driven": row.get("Kms_Driven"),
                    "Owner": row.get("Owner", 0),
                    "Fuel_Type": row.get("Fuel_Type", "Petrol"),
                    "Seller_Type": row.get("Seller_Type", "Dealer"),
                    "Transmission": row.get("Transmission", "Manual"),
                }
                cleaned = validate_and_clean_input(payload)
                pred = predictor.predict(
                    present_price=cleaned["Present_Price"],
                    kms_driven=cleaned["Kms_Driven"],
                    owner=cleaned["Owner"],
                    year=cleaned["Year"],
                    fuel_type=cleaned["Fuel_Type"],
                    seller_type=cleaned["Seller_Type"],
                    transmission=cleaned["Transmission"],
                )
                row["Predicted_Price_Lakhs"] = pred["estimated_price_lakhs"]
                row["Estimated_INR"] = pred["estimated_price_inr"]
            except Exception:
                row["Predicted_Price_Lakhs"] = "ERROR"
                row["Estimated_INR"] = "ERROR"

            writer.writerow(row)
            processed_count += 1

    print(f"Successfully processed {processed_count} rows. Saved to '{args.output}'.\n")


def main():
    parser = argparse.ArgumentParser(
        description="Car Price Valuation Predictor CLI",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Predict subcommand
    pred_parser = subparsers.add_parser("predict", help="Predict valuation for a single vehicle")
    pred_parser.add_argument("--year", type=int, required=True, help="Year of manufacture")
    pred_parser.add_argument("--present-price", type=float, required=True, help="Ex-showroom price in Lakhs")
    pred_parser.add_argument("--kms", type=int, required=True, help="Total kms driven")
    pred_parser.add_argument("--owner", type=int, default=0, choices=[0, 1, 3], help="Previous owners (0, 1, 3)")
    pred_parser.add_argument("--fuel", type=str, default="Petrol", choices=["Petrol", "Diesel", "CNG"], help="Fuel type")
    pred_parser.add_argument("--seller", type=str, default="Dealer", choices=["Dealer", "Individual"], help="Seller type")
    pred_parser.add_argument("--transmission", type=str, default="Manual", choices=["Manual", "Automatic"], help="Transmission")
    pred_parser.set_defaults(func=run_single_prediction)

    # Batch subcommand
    batch_parser = subparsers.add_parser("batch", help="Batch predict on CSV file")
    batch_parser.add_argument("--input", "-i", type=str, required=True, help="Path to input CSV")
    batch_parser.add_argument("--output", "-o", type=str, default="predictions_output.csv", help="Path to output CSV")
    batch_parser.set_defaults(func=run_batch_prediction)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
