from fastapi import FastAPI
app = FastAPI (
    title="Lumora AI API",
    description="AI-powered study assistant backend",
    version="0.0.1"
)

@app.get("/")
def home():
    return{
        "message": "Welcome to Lumora AI API"
    }