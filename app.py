from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load models and artifacts
try:
    with open('medical_cost_random_forest_model.pkl', 'rb') as f:
        model = joblib.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = joblib.load(f)
    with open('feature_columns.pkl', 'rb') as f:
        feature_columns = joblib.load(f)
    print("Models loaded successfully.")
except FileNotFoundError as e:
    print(f"Error loading model files: {e}")
    model = None
    scaler = None
    feature_columns = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model or not scaler or not feature_columns:
        return jsonify({'error': 'Model files not loaded properly.'}), 500

    try:
        data = request.json
        
        # Extract features
        age = float(data.get('age'))
        sex = data.get('sex')
        bmi = float(data.get('bmi'))
        children = int(data.get('children'))
        smoker = data.get('smoker')
        region = data.get('region')

        # Custom Preprocessing to match feature_columns
        # columns: ['age', 'bmi', 'children', 'sex_male', 'smoker_yes', 'region_northwest', 'region_southeast', 'region_southwest']
        
        # Initialize dictionary with zeros
        processed_data = {col: 0.0 for col in feature_columns}
        
        # 1. Numerical
        processed_data['age'] = age
        processed_data['bmi'] = bmi
        processed_data['children'] = children
        
        # 2. Binary
        if sex.lower() == 'male':
            processed_data['sex_male'] = 1.0
        else:
            processed_data['sex_male'] = 0.0 # female
            
        if smoker.lower() == 'yes':
            processed_data['smoker_yes'] = 1.0
        else:
            processed_data['smoker_yes'] = 0.0 # no
            
        # 3. Categorical (Region)
        # 'northeast' is the reference category (all zeros) based on available columns
        r = region.lower()
        if r == 'northwest':
            processed_data['region_northwest'] = 1.0
        elif r == 'southeast':
            processed_data['region_southeast'] = 1.0
        elif r == 'southwest':
            processed_data['region_southwest'] = 1.0
        # else northeast or unknown -> all 0
        
        # Create DataFrame in correct order
        input_df = pd.DataFrame([processed_data])
        
        # Reorder to ensure exact match (though dict preserves insertion order in recent python, force it)
        input_df = input_df[feature_columns]
        
        # Scale
        input_scaled = scaler.transform(input_df)
        
        prediction = model.predict(input_scaled)
        cost = round(prediction[0], 2)
        
        return jsonify({'predicted_cost': cost})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
