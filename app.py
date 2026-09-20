import os
import numpy as np
import io
import json
from flask import Flask, request, jsonify, render_template, url_for
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

app = Flask(__name__)

# Load the pre-trained model
try:
    model = load_model('skin_condition_model.h5')
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# Define the class labels and load recommendations
class_labels = ['akiec', 'bcc', 'bkl', 'df', 'nv', 'vasc']

try:
    with open('products.json', 'r') as f:
        product_recommendations = json.load(f)
except FileNotFoundError:
    product_recommendations = {}

try:
    with open('doctors.json', 'r') as f:
        doctor_data = json.load(f)
except FileNotFoundError:
    doctor_data = []

@app.route('/')
def index():
    return render_template('index.html', doctors=doctor_data)

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500

    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    try:
        img_bytes = io.BytesIO(file.read())
        img = image.load_img(img_bytes, target_size=(128, 128))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = preprocess_input(img_array)

        predictions = model.predict(img_array)[0]
        
        predicted_class_index = np.argmax(predictions)
        predicted_class = class_labels[predicted_class_index]
        confidence = float(predictions[predicted_class_index])

        all_predictions = {label: float(prob) for label, prob in zip(class_labels, predictions)}

        recommendations = product_recommendations.get(predicted_class, [])

        response = {
            'prediction': predicted_class,
            'confidence': confidence,
            'recommendations': recommendations,
            'all_predictions': all_predictions
        }
        return jsonify(response)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)