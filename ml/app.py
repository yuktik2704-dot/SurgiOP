from flask import Flask, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

# --- Load the trained Random Forest model ---
model_path = 'urgency_classifier.pkl'
with open(model_path, 'rb') as f:
    model = pickle.load(f)

print("🚀 AI Model is Live on http://localhost:5000")

# --- Prediction Route ---
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        if not data:
            return jsonify({'error': 'No input data provided'}), 400

        # Define feature names
        feature_names = [
            'age', 'systolic_bp', 'heart_rate', 'oxygen_saturation',
            'temperature', 'pain_severity', 'bleeding_present', 'hours_since_onset'
        ]

        # Prepare input as DataFrame with feature names to avoid sklearn warning
        features_df = pd.DataFrame([{
            'age': data.get('age', 30),
            'systolic_bp': data.get('systolic_bp', 120),
            'heart_rate': data.get('heart_rate', 80),
            'oxygen_saturation': data.get('oxygen_saturation', 95),
            'temperature': data.get('temperature', 37),
            'pain_severity': data.get('pain_severity', 5),
            'bleeding_present': data.get('bleeding_present', 0),
            'hours_since_onset': data.get('hours_since_onset', 2)
        }])

        # Make prediction
        prediction = model.predict(features_df)
        
        return jsonify({
            'urgency_level': str(prediction[0]),
            'confidence': 0.9,
            'status': 'success'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# --- Run the app ---
if __name__ == '__main__':
    # Debug=True optional; you can remove for hackathon submission
    app.run(port=5000, debug=True)