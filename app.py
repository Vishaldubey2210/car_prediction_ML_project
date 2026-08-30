from flask import Flask, render_template, request, jsonify
from datetime import datetime
from predictor import predictor
from schemas import validate_and_clean_input, ValidationError
from logger_config import logger, register_request_logging_middleware

app = Flask(__name__)
register_request_logging_middleware(app)

@app.route('/', methods=['GET'])
def Home():
    return render_template('index.html')

@app.route('/docs', methods=['GET'])
def swagger_docs():
    """Renders interactive Swagger UI documentation for API endpoints."""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>Car Price API Docs | Swagger UI</title>
        <link rel="stylesheet" href="https://unpkg.com/swagger-ui-dist@5/swagger-ui.css" />
        <style>body { margin: 0; background: #0f172a; } .swagger-ui { filter: invert(88%) hue-rotate(180deg); }</style>
    </head>
    <body>
        <div id="swagger-ui"></div>
        <script src="https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js"></script>
        <script>
            window.onload = () => {
                window.ui = SwaggerUIBundle({
                    url: '/openapi.yaml',
                    dom_id: '#swagger-ui',
                });
            };
        </script>
    </body>
    </html>
    """, 200

@app.route('/openapi.yaml', methods=['GET'])
def get_openapi_spec():
    """Serves the OpenAPI 3.0 specification file."""
    with open('openapi.yaml', 'r', encoding='utf-8') as f:
        return f.read(), 200, {'Content-Type': 'text/yaml; charset=utf-8'}

@app.route("/predict", methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            form_payload = {
                'Year': request.form.get('Year'),
                'Present_Price': request.form.get('Present_Price'),
                'Kms_Driven': request.form.get('Kms_Driven'),
                'Owner': request.form.get('Owner'),
                'Fuel_Type': request.form.get('Fuel_Type_Petrol', 'Petrol'),
                'Seller_Type': request.form.get('Seller_Type_Individual', 'Dealer'),
                'Transmission': request.form.get('Transmission_Mannual', 'Manual')
            }

            cleaned = validate_and_clean_input(form_payload)

            result = predictor.predict(
                present_price=cleaned['Present_Price'],
                kms_driven=cleaned['Kms_Driven'],
                owner=cleaned['Owner'],
                year=cleaned['Year'],
                fuel_type=cleaned['Fuel_Type'],
                seller_type=cleaned['Seller_Type'],
                transmission=cleaned['Transmission'],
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

        try:
            cleaned = validate_and_clean_input(data)
        except ValidationError as ve:
            return jsonify({
                "success": False,
                "error": str(ve),
                "validation_errors": ve.errors
            }), 422

        result = predictor.predict(
            present_price=cleaned['Present_Price'],
            kms_driven=cleaned['Kms_Driven'],
            owner=cleaned['Owner'],
            year=cleaned['Year'],
            fuel_type=cleaned['Fuel_Type'],
            seller_type=cleaned['Seller_Type'],
            transmission=cleaned['Transmission'],
        )

        status_code = 200 if result['success'] else 422
        return jsonify(result), status_code
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
