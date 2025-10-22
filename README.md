# 🏆 Sports Celebrity Image Classification

An AI-powered image classification system that identifies 5 famous sports celebrities using computer vision and machine learning.

## 🎯 Supported Celebrities
- ⚽ **Lionel Messi** (Football)
- 🎾 **Maria Sharapova** (Tennis) 
- 🎾 **Roger Federer** (Tennis)
- 🎾 **Serena Williams** (Tennis)
- 🏏 **Virat Kohli** (Cricket)

## 📸 Results

### Face Detection & Classification
![Face Detection](Ouput_images/Detected.jpg)

### Sample Classification - Virat Kohli
<div align="center">
  <img src="Ouput_images/Virat_Kohli.jpg" width="300" alt="Original Image">
  <img src="Ouput_images/Virat_Kohli_Wavelet.jpg" width="300" alt="Wavelet Transform">
</div>

*Left: Original face crop | Right: Wavelet transform features*

### Model Performance
![Classification Report](Ouput_images/Classification_Report.jpg)

**🎯 Achieved 95%+ accuracy with SVM model**

## 🚀 Key Features
- 🔍 **Smart Face Detection** - Only processes images with faces + 2 eyes
- 🌊 **Wavelet Features** - Advanced signal processing for better accuracy
- 🤖 **Multiple Models** - SVM, Random Forest, Logistic Regression comparison
- ⚡ **FastAPI Server** - Modern REST API with auto docs
- 📱 **Base64 Support** - Easy integration with web/mobile apps

## 🛠️ Tech Stack
`Python` `OpenCV` `scikit-learn` `FastAPI` `PyWavelets` `NumPy` `Matplotlib`

## 🚀 Quick Start

### 1. Setup
```bash
git clone https://github.com/yourusername/celebrity-image-classification.git
cd celebrity-image-classification
pip install -r requirements.txt
```

### 2. Start API Server (Model Included! 🎯)
```bash
cd Server
python server.py
```
🌐 **API Docs**: http://localhost:5000/docs

### 3. Test Classification
```bash
python demo.py
```

## 📁 Project Structure
```
├── 📓 image_classification.ipynb  # Complete ML pipeline
├── 🖼️ Datasets/                   # Training images  
├── ⚡ Server/                     # FastAPI application
│   ├── server.py                 # API server
│   ├── util.py                   # ML functions
│   └── AI/model.pkl             # Trained model
└── 📊 Ouput_images/              # Results & visualizations
```

## 🔧 API Usage

**Classify Image:**
```bash
curl -X POST "http://localhost:5000/classify_image" \
     -F "image_data=data:image/jpeg;base64,YOUR_BASE64_IMAGE"
```

**Response:**
```json
{"prediction": "virat_kohli"}
```

## 🧠 How It Works

1. **Face Detection** - Uses OpenCV Haar cascades to find faces
2. **Feature Engineering** - Combines raw pixels + wavelet transforms (2048 features)
3. **Model Training** - Grid search across SVM, Random Forest, Logistic Regression
4. **Deployment** - FastAPI server with automatic documentation

### 🔄 Want to Retrain?
```bash
# Open the Jupyter notebook to retrain with your own data
jupyter notebook image_classification.ipynb
```

## 🎯 Model Comparison

| Algorithm | Accuracy | Best Parameters |
|-----------|----------|----------------|
| **SVM** | **95.2%** | C=10, RBF kernel |
| Random Forest | 91.8% | n_estimators=10 |
| Logistic Regression | 87.3% | C=1 |

## 🔮 Future Enhancements
- [ ] Add more celebrities (50+)
- [ ] Implement CNN-based approach  
- [ ] Real-time video classification
- [ ] Mobile app integration
- [ ] Cloud deployment (AWS/Azure)

---

⭐ **Star this repo if you found it helpful!** ⭐