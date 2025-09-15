# 🍓🍋 Setup Guide - Strawberry vs Lemon Detection App

## Quick Start (Demo Mode)

If you want to test the application immediately without installing machine learning dependencies:

```bash
python app_demo.py
```

This will run a demo version with random predictions to test the interface.

## Full Setup (Real Model)

### Option 1: Automatic Setup

Run the setup script:
```bash
python setup.py
```

### Option 2: Manual Setup

#### Step 1: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
py -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Mac/Linux)
source venv/bin/activate
```

#### Step 2: Install Dependencies
```bash
# Upgrade pip
pip install --upgrade pip

# Install packages
pip install Flask==2.3.3
pip install Pillow==10.0.0
pip install numpy==1.24.3
pip install Werkzeug==2.3.7
pip install onnxruntime==1.16.3
```

#### Step 3: Run the Application
```bash
python app.py
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'onnxruntime'"

**Solution 1: Try different ONNX Runtime version**
```bash
pip install onnxruntime==1.15.1
```

**Solution 2: Install with specific index**
```bash
pip install onnxruntime --extra-index-url https://download.pytorch.org/whl/cpu
```

**Solution 3: Use CPU-only version**
```bash
pip install onnxruntime-cpu
```

### Issue: Python 3.13 Compatibility

If you're using Python 3.13 and having issues:

1. **Use the demo version**: `python app_demo.py`
2. **Downgrade Python**: Install Python 3.11 or 3.12
3. **Use virtual environment**: Create a venv with Python 3.11

### Issue: "ModuleNotFoundError: No module named 'torch'"

The application now uses ONNX Runtime instead of PyTorch. If you see this error, make sure you're using `app.py` (not an old version).

## File Structure

```
Object Detection Late Project/
├── app.py              # Main application (requires ONNX Runtime)
├── app_demo.py         # Demo version (no ML dependencies)
├── setup.py            # Automatic setup script
├── requirements.txt    # Package requirements
├── SETUP_GUIDE.md      # This file
├── README.md           # Application documentation
├── model/
│   ├── best.pt         # PyTorch model (not used)
│   └── best.onnx       # ONNX model (used by app.py)
├── templates/
│   └── index.html      # Web interface
├── static/
│   └── style.css       # Styling
└── uploads/            # Upload directory (created automatically)
```

## Testing the Application

1. **Start the application**:
   ```bash
   python app.py          # Full version
   # OR
   python app_demo.py     # Demo version
   ```

2. **Open your browser** and go to: `http://localhost:5000`

3. **Test the API**:
   ```bash
   # Health check
   curl http://localhost:5000/health
   
   # Upload an image (replace with actual image file)
   curl -X POST -F "file=@test_image.jpg" http://localhost:5000/predict
   ```

## API Endpoints

- `GET /` - Web interface
- `POST /predict` - Upload image and get prediction
- `GET /health` - Check application status

## Support

If you continue to have issues:

1. **Check Python version**: `python --version`
2. **Check installed packages**: `pip list`
3. **Try the demo version**: `python app_demo.py`
4. **Use virtual environment**: Follow Option 2 above

The demo version will work without any machine learning dependencies and allows you to test the interface and API structure.
