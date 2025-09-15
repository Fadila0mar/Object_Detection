from flask import Flask, request, jsonify, render_template
import os
import random

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if the uploaded file has an allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def predict_image(image):
    """Demo prediction function - returns random results for testing"""
    try:
        # This is a demo function that returns random predictions
        # In the real version, this would use your ONNX model
        
        # Simulate processing time
        import time
        time.sleep(0.5)
        
        # Random prediction for demo
        predictions = ['strawberry', 'lemon']
        predicted_class = random.choice(predictions)
        confidence_score = random.uniform(0.75, 0.98)
        
        return predicted_class, confidence_score
        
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
        
        # For demo purposes, we'll just use the filename to simulate processing
        # In the real version, you would load and process the image here
        
        # Make prediction (demo version)
        predicted_class, confidence = predict_image(file.filename)
        
        if predicted_class is None:
            return jsonify({'error': 'Failed to make prediction'}), 500
        
        # Prepare response
        response = {
            'success': True,
            'prediction': predicted_class,
            'confidence': round(confidence * 100, 2),
            'message': f'The image is predicted to be a {predicted_class} with {round(confidence * 100, 2)}% confidence.',
            'note': 'This is a demo version. Install ONNX Runtime to use the real model.'
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy', 
        'model_loaded': False,
        'note': 'Demo mode - install ONNX Runtime for real predictions'
    })

if __name__ == '__main__':
    print("Starting Flask application in DEMO mode...")
    print("To use the real model, install ONNX Runtime and use app.py")
    app.run(debug=True, host='0.0.0.0', port=5000)
