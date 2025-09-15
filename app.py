from flask import Flask, request, jsonify, render_template
import onnxruntime as ort
import numpy as np
from PIL import Image
import io
import base64
import os
import json

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load the model
MODEL_PATH = 'model/best.onnx'
model = None

def load_model():
    """Load the ONNX model"""
    global model
    try:
        model = ort.InferenceSession(MODEL_PATH)
        print("ONNX Model loaded successfully!")
        return True
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

def allowed_file(filename):
    """Check if the uploaded file has an allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image):
    """Preprocess the image for ONNX model (float32 NCHW, 640x640)."""
    # Convert to RGB if necessary
    if image.mode != 'RGB':
        image = image.convert('RGB')

    # Resize to model expected size 640x640 (YOLO-style)
    target_size = (640, 640)
    image = image.resize(target_size)

    # Convert to numpy array in [0,1] as float32 (no ImageNet normalization)
    image_array = np.asarray(image, dtype=np.float32) / np.float32(255.0)

    # Transpose to CHW format and add batch dimension
    image_array = np.transpose(image_array, (2, 0, 1)).astype(np.float32, copy=False)
    image_array = np.expand_dims(image_array, axis=0)
    image_array = np.ascontiguousarray(image_array, dtype=np.float32)

    return image_array

def predict_image(image):
    """Make prediction on the image using YOLO object detection"""
    try:
        # Preprocess the image
        image_array = preprocess_image(image)

        # Get input name from model
        input_name = model.get_inputs()[0].name

        # Make prediction
        outputs = model.run(None, {input_name: image_array})
        predictions = outputs[0]  # Shape: (1, 6, 8400)

        # YOLO output format: [batch, 6, num_detections]
        # 6 values per detection: [x_center, y_center, width, height, confidence, class]
        predictions = predictions[0].T  # Transpose to (8400, 6)

        # Filter predictions by confidence threshold
        confidence_threshold = 0.5
        confidences = predictions[:, 4]
        class_ids = predictions[:, 5]
        
        # Get predictions above confidence threshold
        valid_indices = confidences > confidence_threshold
        
        if not np.any(valid_indices):
            # No confident predictions found, return the highest confidence prediction
            best_idx = np.argmax(confidences)
            best_confidence = float(confidences[best_idx])
            best_class = int(class_ids[best_idx])
        else:
            # Use the most confident valid prediction
            valid_confidences = confidences[valid_indices]
            valid_classes = class_ids[valid_indices]
            best_idx = np.argmax(valid_confidences)
            best_confidence = float(valid_confidences[best_idx])
            best_class = int(valid_classes[best_idx])

        # Map class IDs to labels (adjust these based on your model's training)
        class_labels = {0: 'strawberry', 1: 'lemon'}
        predicted_class = class_labels.get(best_class, f'class_{best_class}')

        return predicted_class, best_confidence

    except Exception as e:
        print(f"Error during prediction: {e}")
        return None, None

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle image upload and prediction"""
    try:
        # Check if file is present in request
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Check if file type is allowed
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Please upload an image file.'}), 400
        
        # Read and process the image
        image = Image.open(io.BytesIO(file.read()))
        
        # Make prediction
        predicted_class, confidence = predict_image(image)
        
        if predicted_class is None:
            return jsonify({'error': 'Failed to make prediction'}), 500
        
        # Prepare response
        response = {
            'success': True,
            'prediction': predicted_class,
            'confidence': round(confidence * 100, 2),
            'message': f'The image is predicted to be a {predicted_class} with {round(confidence * 100, 2)}% confidence.'
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'model_loaded': model is not None})

if __name__ == '__main__':
    # Load model on startup
    if load_model():
        print("Starting Flask application...")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("Failed to load model. Please check the model file.")
