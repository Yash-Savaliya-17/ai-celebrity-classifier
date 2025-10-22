from fastapi import FastAPI, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import util
import uvicorn

# Create FastAPI app
app = FastAPI(
    title="Sports Celebrity Image Classification API",
    description="AI-powered image classification for sports celebrities using computer vision and machine learning",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/classify_image")
async def classify_image(image_data: str = Form(...)):
    """
    Classify a sports celebrity image
    
    - **image_data**: Base64 encoded image data (format: "data:image/jpeg;base64,...")
    
    Returns the predicted celebrity name
    """
    try:
        result = util.classify_image(image_data)
        return {"prediction": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing image: {str(e)}")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Sports Celebrity Image Classification API", "status": "running"}

@app.get("/celebrities")
async def get_celebrities():
    """Get list of supported celebrities"""
    return {
        "celebrities": [
            "lionel_messi",
            "maria_sharapova", 
            "roger_federer",
            "serena_williams",
            "virat_kohli"
        ]
    }

if __name__ == '__main__':
    print("Starting FastAPI Server for Sports Celebrity Image Classification")
    util.load_saved_models()
    uvicorn.run(app, host="0.0.0.0", port=5000)

