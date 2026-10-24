from flask import Flask, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

MODEL_PATH = 'rf_traffic_volume_regressor.joblib'
SCALER_PATH = 'feature_scaler.joblib'

def load_artifacts():
    if os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH):
        return joblib.load(MODEL_PATH), joblib.load(SCALER_PATH)
    return None, None

@app.route('/predict_traffic', methods=['POST'])
def predict_traffic():
    model, scaler = load_artifacts()
    if not model or not scaler:
        return jsonify({"status": "error", "message": "Required model or scaler binaries not found!"}), 500
    
    data = request.get_json(force=True, silent=True)
    if not data:
         return jsonify({"status": "error", "message": "Invalid or empty JSON body"}), 400

    required_features = [
        'temp', 'rain_1h', 'snow_1h', 'is_holiday', 'is_low_visibility',
        'hour_sin', 'hour_cos', 'day_sin', 'day_cos', 'month_sin', 'month_cos'
    ]

    missing_keys = [feat for col in required_features if (feat := col) not in data]
    if missing_keys:
        return jsonify({"status": "error", "message": f"Missing features: {missing_keys}"}), 400

    try:
        raw_input = np.array([[data[feat] for feat in required_features]])
        scaled_input = scaler.transform(raw_input)
        prediction = model.predict(scaled_input)[0]
        
        return jsonify({
            "status": "success",
            "predicted_traffic_volume": round(float(prediction), 2),
            "unit": "vehicles/hour"
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
