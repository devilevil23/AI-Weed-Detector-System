# 🌿 WeedWatch - AI Weed Detector

An intelligent weed detection system powered by deep learning that can identify weeds in images and videos with high accuracy.

## ✨ Features

- **🖼️ Image Analysis**: Upload and analyze individual images for weed detection
- **🎥 Video Processing**: Process videos with real-time weed detection overlay
- **📊 Confidence Scoring**: Get detailed confidence percentages for predictions
- **🔄 Batch Processing**: Analyze multiple images at once
- **🎨 Modern GUI**: User-friendly interface built with ttkbootstrap
- **📱 Cross-Platform**: Works on Windows, macOS, and Linux

## 🚀 Quick Start

### Prerequisites
- Python 3.6 or higher
- pip package manager

### Installation

1. **Clone or download this repository**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   
   **Option A - Double-click launcher (Windows):**
   - Double-click `run_gui.bat`
   
   **Option B - Python launcher:**
   ```bash
   python run_gui.py
   ```
   
   **Option C - Direct launch:**
   ```bash
   cd "CLI app"
   python GuiApp.py
   ```

## 📁 Project Structure

```
AI-Weed-Detector/
├── CLI app/                 # Main application files
│   ├── GuiApp.py           # Modern GUI application
│   ├── app.py              # Command-line interface
│   ├── batch_inference.py  # Batch processing script
│   ├── Inference.py        # Inference logic
│   ├── Model.py            # Model loading utilities
│   ├── Prediction.py       # Prediction utilities
│   └── Preprocess.py       # Image preprocessing
├── models/                 # AI model files
│   ├── trained-model.h5    # Pre-trained CNN model
│   └── model.py           # Model training script
├── Dataset/               # Training data (create if needed)
│   ├── train/
│   │   ├── weed/         # Weed images
│   │   └── non_weed/     # Non-weed images
│   └── train_images/     # Unlabeled images
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── run_gui.py           # Cross-platform launcher
├── run_gui.bat          # Windows launcher
└── README.md            # This file
```

## 🎯 Usage

### GUI Application (Recommended)

1. **Launch the GUI** using any of the methods above
2. **Upload an image** by clicking "📂 Upload Image"
3. **Click "🔍 Analyze Image"** to get predictions
4. **View results** with confidence scores
5. **For videos**, click "🎥 Upload Video" to process video files

### Command Line Interface

```bash
cd "CLI app"
python app.py path/to/your/image.jpg
```

### Batch Processing

```bash
cd "CLI app"
python batch_inference.py
```

## 🔧 Configuration

Edit `config.py` to customize:
- Model paths
- Dataset directories  
- Output locations
- Image processing settings

## 🏗️ Model Training

To train your own model:

1. **Prepare your dataset:**
   ```
   Dataset/
   ├── train/
   │   ├── weed/        # Add weed images here
   │   └── non_weed/    # Add non-weed images here
   ```

2. **Run the training script:**
   ```bash
   cd models
   python model.py
   ```

## 📊 Model Performance

The current model achieves:
- **Accuracy**: ~90%+ on test data
- **Input Size**: 128x128 pixels
- **Classes**: Weed vs Non-Weed
- **Architecture**: Convolutional Neural Network (CNN)

## 🛠️ Troubleshooting

### Common Issues

**"Model not found" error:**
- Ensure `models/trained-model.h5` exists
- Check file permissions

**Import errors:**
- Install all requirements: `pip install -r requirements.txt`
- Check Python version (3.6+ required)

**Video processing issues:**
- Ensure OpenCV is properly installed
- Try different video formats (MP4, AVI)

**GUI not starting:**
- Install ttkbootstrap: `pip install ttkbootstrap`
- Check display settings

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source. Feel free to use and modify as needed.

## 🙏 Acknowledgments

- Built with TensorFlow/Keras for deep learning
- GUI powered by ttkbootstrap
- Image processing with OpenCV and PIL

---

**Happy Weed Detecting! 🌱**