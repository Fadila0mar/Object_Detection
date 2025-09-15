# Strawberry vs Lemon Object Detection App

A Flask-based web application that uses a PyTorch deep learning model to classify images as either strawberries or lemons. The application provides a user-friendly interface for uploading images and receiving real-time predictions with confidence scores.

## 🍓🍋 Features

- **Real-time Image Classification**: Upload images to get instant predictions
- **High Accuracy**: Uses a trained PyTorch model for reliable classification
- **User-Friendly Interface**: Modern, responsive web interface with drag-and-drop functionality
- **Confidence Scoring**: Shows prediction confidence as a percentage
- **JSON API**: RESTful API endpoint for programmatic access
- **Image Preview**: Preview uploaded images before prediction
- **Error Handling**: Comprehensive error handling and user feedback

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure your model files are in the correct location**:
   - `model/best.pt` - Your trained PyTorch model
   - `model/best.onnx` - Optional ONNX model (not used in current implementation)

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## 📁 Project Structure

```
Object Detection Late Project/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── model/                # Model directory
│   ├── best.pt          # PyTorch model file
│   └── best.onnx        # ONNX model file (optional)
├── templates/            # HTML templates
│   └── index.html       # Main web interface
├── static/              # Static files (CSS, JS, images)
│   └── style.css        # Application styles
└── uploads/             # Upload directory (created automatically)
```

## 🔧 API Endpoints

### POST /predict
Upload an image and get a prediction.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: `file` (image file)

**Response:**
```json
{
    "success": true,
    "prediction": "strawberry",
    "confidence": 95.67,
    "message": "The image is predicted to be a strawberry with 95.67% confidence."
}
```

### GET /health
Check application health and model status.

**Response:**
```json
{
    "status": "healthy",
    "model_loaded": true
}
```

## 🎨 User Interface

The application features a modern, responsive web interface with:

- **Drag & Drop Upload**: Simply drag images onto the upload area
- **Image Preview**: See your uploaded image before prediction
- **Visual Feedback**: Loading animations and progress indicators
- **Confidence Visualization**: Animated confidence bars
- **Mobile Responsive**: Works on desktop, tablet, and mobile devices
- **Error Handling**: Clear error messages and user guidance

## 🧠 Model Information

- **Model Type**: PyTorch (.pt) format
- **Classes**: 2 classes (strawberry, lemon)
- **Input Size**: 224x224 pixels
- **Preprocessing**: Standard ImageNet normalization
- **Architecture**: Compatible with standard CNN architectures

## 🔧 Configuration

The application can be configured by modifying the following in `app.py`:

- **Model Path**: Change `MODEL_PATH` to point to your model file
- **Upload Folder**: Modify `UPLOAD_FOLDER` for different storage location
- **Allowed Extensions**: Update `ALLOWED_EXTENSIONS` for different file types
- **Server Settings**: Modify host, port, and debug settings in the `if __name__ == '__main__'` block

## 🛠️ Troubleshooting

### Common Issues

1. **Model Loading Error**:
   - Ensure `model/best.pt` exists and is a valid PyTorch model
   - Check that the model was saved with `torch.save()`

2. **Import Errors**:
   - Install all dependencies: `pip install -r requirements.txt`
   - Ensure you're using Python 3.8+

3. **Upload Issues**:
   - Check file permissions for the uploads directory
   - Ensure uploaded files are valid image formats

4. **Prediction Errors**:
   - Verify the model expects the same input format
   - Check that the model was trained on similar data

### Debug Mode

Run the application in debug mode for detailed error information:
```bash
python app.py
```
Debug mode is enabled by default in the current configuration.

## 📝 Usage Examples

### Using the Web Interface

1. Open `http://localhost:5000` in your browser
2. Drag and drop an image or click "Browse Files"
3. Click "Predict Image" to get the classification
4. View the results with confidence score

### Using the API

```python
import requests

# Upload and predict an image
with open('test_image.jpg', 'rb') as f:
    response = requests.post('http://localhost:5000/predict', files={'file': f})
    result = response.json()
    print(f"Prediction: {result['prediction']}")
    print(f"Confidence: {result['confidence']}%")
```

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with Flask and PyTorch
- Uses Font Awesome icons
- Google Fonts (Poppins) for typography
- Modern CSS gradients and animations
