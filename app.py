from flask import Flask, render_template, request, jsonify
from datetime import datetime
from predictor import predictor

app = Flask(__name__)

@app.route('/', methods=['GET'])
def Home():
    return render_template('index.html')

@app.route("/predict", methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            year = int(request.form['Year'])
            present_price = float(request.form['Present_Price'])
            kms_driven = int(request.form['Kms_Driven'])
            owner = int(request.form['Owner'])
            fuel_type = request.form.get('Fuel_Type_Petrol', 'Petrol')
            seller_type = request.form.get('Seller_Type_Individual', 'Dealer')
            transmission = request.form.get('Transmission_Mannual', 'Manual')

            result = predictor.predict(
                present_price=present_price,
                kms_driven=kms_driven,
                owner=owner,
                year=year,
                fuel_type=fuel_type,
                seller_type=seller_type,
                transmission=transmission,
            )

            if not result['success']:
                return render_template(
                    'index.html',
                    prediction_text="Sorry, you cannot sell this car (Predicted valuation is negative).",
                    is_error=True,
                )
            else:
                output = result['estimated_price_lakhs']
                return render_template(
                    'index.html',
                    prediction_text=f"Estimated Selling Price: ₹{output} Lakhs",
                    prediction_value=output,
                    depreciation=result['depreciation_percentage'],
                    car_age=result['car_age_years']
                )
        except Exception as e:
            return render_template('index.html', prediction_text=f"Error in processing input: {str(e)}", is_error=True)
    else:
        return render_template('index.html')

@app.route("/api/v1/health", methods=['GET'])
def health_check():
    """Health check endpoint for monitoring and container orchestration."""
    return jsonify({
        "status": "healthy" if predictor.is_loaded else "degraded",
        "model_loaded": predictor.is_loaded,
        "service": "Car Price Prediction API",
        "version": "1.1.0",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200

@app.route("/api/v1/info", methods=['GET'])
def api_info():
    """Returns model metadata, required features, and allowed values."""
    return jsonify({
        "model_type": "RandomForestRegressor",
        "features": {
            "Year": "Year of car manufacture (e.g. 2018)",
            "Present_Price": "Current showroom price in Lakhs INR (e.g. 5.59)",
            "Kms_Driven": "Total kilometers driven (e.g. 27000)",
            "Owner": "Number of previous owners (0, 1, or 3)",
            "Fuel_Type": "Fuel type: 'Petrol', 'Diesel', or 'CNG'",
            "Seller_Type": "Seller type: 'Dealer' or 'Individual'",
            "Transmission": "Transmission type: 'Manual' or 'Automatic'"
        },
        "target": "Selling_Price in Lakhs INR",
        "author": "Vishal Kumar",
        "version": "1.1.0"
    }), 200

@app.route("/api/v1/predict", methods=['POST'])
def api_predict():
    """JSON API endpoint for programmatic car valuation predictions."""
    try:
        data = request.get_json(force=True, silent=True)
        if not data:
            return jsonify({
                "success": False,
                "error": "Invalid request body. Expected JSON payload."
            }), 400

        required_fields = ['Year', 'Present_Price', 'Kms_Driven', 'Owner', 'Fuel_Type', 'Seller_Type', 'Transmission']
        missing = [field for field in required_fields if field not in data]
        if missing:
            return jsonify({
                "success": False,
                "error": f"Missing required fields: {', '.join(missing)}"
            }), 400

        year = int(data['Year'])
        present_price = float(data['Present_Price'])
        kms_driven = int(data['Kms_Driven'])
        owner = int(data['Owner'])
        fuel_type = str(data['Fuel_Type'])
        seller_type = str(data['Seller_Type'])
        transmission = str(data['Transmission'])

        result = predictor.predict(
            present_price=present_price,
            kms_driven=kms_driven,
            owner=owner,
            year=year,
            fuel_type=fuel_type,
            seller_type=seller_type,
            transmission=transmission,
        )

        status_code = 200 if result['success'] else 422
        return jsonify(result), status_code
    except ValueError as ve:
        return jsonify({"success": False, "error": f"Invalid data type: {str(ve)}"}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
