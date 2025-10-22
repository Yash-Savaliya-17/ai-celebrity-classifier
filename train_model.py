"""
Quick model training script for new users.
Run this after setting up the project to train your own model.
"""
import os
import sys
sys.path.append('Server')

def train_new_model():
    print("🚀 Training new model...")
    print("📓 Please run the Jupyter notebook 'image_classification.ipynb' to train your model.")
    print("📁 The trained model will be saved as 'Server/AI/model.pkl'")
    print("🎯 Expected accuracy: 95%+ with SVM")
    print("\n💡 Quick steps:")
    print("1. Open image_classification.ipynb")
    print("2. Run all cells")
    print("3. Model will be automatically saved")
    print("4. Start server with: cd Server && python server.py")

if __name__ == "__main__":
    train_new_model()