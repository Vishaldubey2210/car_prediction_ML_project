from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
from datetime import datetime

app = Flask(__name__)

# Load trained Random Forest model
model = pickle.load(open('random_forest_regression_model.pkl', 'rb'))

@app.route('/', methods=['GET'])
def Home():
    return render_template('index.html')

@app.route("/predict", methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            Year = int(request.form['Year'])
            Present_Price = float(request.form['Present_Price'])
            Kms_Driven = int(request.form['Kms_Driven'])
            Kms_Driven2 = np.log(Kms_Driven) if Kms_Driven > 0 else 0
            Owner = int(request.form['Owner'])
            
            # Fuel type handling (One-Hot Encoded: Petrol, Diesel, CNG)
            Fuel_Type = request.form['Fuel_Type_Petrol']
            if Fuel_Type == 'Petrol':
                Fuel_Type_Petrol = 1
                Fuel_Type_Diesel = 0
            elif Fuel_Type == 'Diesel':
                Fuel_Type_Petrol = 0
                Fuel_Type_Diesel = 1
            else: # CNG
                Fuel_Type_Petrol = 0
                Fuel_Type_Diesel = 0

            # Calculate Car Age (Reference Year 2020 used during model training)
            current_year = datetime.now().year
            car_age = current_year - Year
            if car_age < 0:
                car_age = 0

            # Seller Type handling
            Seller_Type_Individual = request.form['Seller_Type_Individual']
            Seller_Type_Individual = 1 if Seller_Type_Individual == 'Individual' else 0

            # Transmission handling
            Transmission_Mannual = request.form['Transmission_Mannual']
            Transmission_Mannual = 1 if Transmission_Mannual == 'Mannual' else 0

            # Model prediction: [[Present_Price, Kms_Driven2, Owner, Year(Age), Fuel_Type_Diesel, Fuel_Type_Petrol, Seller_Type_Individual, Transmission_Mannual]]
            prediction = model.predict([[Present_Price, Kms_Driven2, Owner, car_age, Fuel_Type_Diesel, Fuel_Type_Petrol, Seller_Type_Individual, Transmission_Mannual]])
            output = round(prediction[0], 2)

            if output < 0:
                return render_template('index.html', prediction_text="Sorry, you cannot sell this car (Predicted valuation is negative).", is_error=True)
            else:
                return render_template('index.html', prediction_text=f"Estimated Selling Price: ₹{output} Lakhs", prediction_value=output)
        except Exception as e:
            return render_template('index.html', prediction_text=f"Error in processing input: {str(e)}", is_error=True)
    else:
        return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True, port=5000)

