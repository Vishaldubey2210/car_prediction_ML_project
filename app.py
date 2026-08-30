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

if __name__ == "__main__":
    app.run(debug=True, port=5000)
