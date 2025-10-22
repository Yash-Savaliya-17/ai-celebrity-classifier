"""
Demo script for Celebrity Image Classification API

This script demonstrates how to use the classification API
with sample images and test the model performance.
"""

import requests
import base64
import os
from pathlib import Path

API_URL = "http://localhost:5000/classify_image"

def encode_image_to_base64(image_path):
    """Convert image file to base64 string"""
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode()
        return f"data:image/jpeg;base64,{encoded_string}"

def classify_image(image_path):
    """Send image to API for classification"""
    try:
        image_data = encode_image_to_base64(image_path)
        
        response = requests.post(
            API_URL,
            data={"image_data": image_data},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get('prediction', 'Unknown')
        else:
            return f"Error: {response.status_code}"
            
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to API. Make sure the server is running."
    except Exception as e:
        return f"Error: {str(e)}"

def demo_classification():
    """Demo the classification with test images"""
    print("🚀 Celebrity Image Classification Demo")
    print("="*50)
    
    # Check if server is running
    try:
        response = requests.get("http://localhost:5000/")
        if response.status_code == 200:
            print("✅ FastAPI server is running!")
        else:
            print("❌ Server is not running. Please start the FastAPI server first:")
            print("   cd Server && python server.py")
            return
    except:
        print("❌ Server is not running. Please start the FastAPI server first:")
        print("   cd Server && python server.py")
        return
    
    # Test with sample images if available
    test_images_dir = Path("Server/test_images")
    if test_images_dir.exists():
        print("📁 Testing with sample images:")
        
        for image_file in test_images_dir.glob("*.*"):
            if image_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.webp']:
                print(f"\n🖼️  Testing: {image_file.name}")
                result = classify_image(image_file)
                print(f"   Prediction: {result}")
    else:
        print("📁 No test images found in Server/test_images/")
        print("   Please add some celebrity images to test the classifier")

def interactive_demo():
    """Interactive demo - user provides image path"""
    print("\n🔄 Interactive Mode")
    print("-" * 30)
    
    while True:
        image_path = input("\nEnter image path (or 'quit' to exit): ").strip()
        
        if image_path.lower() == 'quit':
            break
            
        if not os.path.exists(image_path):
            print("❌ File not found!")
            continue
            
        print("🔄 Classifying...")
        result = classify_image(image_path)
        print(f"✅ Result: {result}")

if __name__ == "__main__":
    demo_classification()
    
    # Ask if user wants interactive mode
    choice = input("\nWould you like to try interactive mode? (y/n): ")
    if choice.lower() == 'y':
        interactive_demo()
    
    print("\n👋 Demo completed!")