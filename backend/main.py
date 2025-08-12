#!/usr/bin/env python3
"""
FastAPI backend for DALL-E 2 web interface
Provides REST API for the Next.js frontend
"""

import os
import sys
import json
import asyncio
from pathlib import Path
from typing import Optional, List, Dict, Any
from datetime import datetime
from fastapi import FastAPI, HTTPException, BackgroundTasks, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
import uvicorn

# Add parent directory to path to import dalle2_generator
sys.path.append(str(Path(__file__).parent.parent))
from dalle2_generator import DALLE2Generator

# Initialize FastAPI app
app = FastAPI(title="DALL-E 2 API", version="1.0.0")

# Configure CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Local Next.js dev
        "https://*.vercel.app",   # Vercel deployments
        "*"  # Allow all origins for simplicity (adjust for production)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize generator cache
generators = {}

# Request/Response models
class GenerateRequest(BaseModel):
    prompt: str
    size: str = "1024x1024"
    n: int = 1

class GenerateResponse(BaseModel):
    job_id: str
    status: str
    prompt: str
    enhanced_prompt: Optional[str]
    images: List[Dict[str, Any]]
    created_at: str
    error: Optional[str] = None

class HistoryResponse(BaseModel):
    generations: List[Dict[str, Any]]
    total: int

# In-memory job storage (for simplicity)
jobs = {}
job_counter = 0

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "DALL-E 2 Backend API",
        "version": "1.0.0"
    }

@app.post("/api/generate", response_model=GenerateResponse)
async def generate_image(
    request: GenerateRequest,
    x_api_key: Optional[str] = Header(None)
):
    """Generate images using DALL-E 2"""
    global job_counter
    
    # Check for API key
    if not x_api_key:
        raise HTTPException(status_code=401, detail="API key required. Please provide X-API-Key header.")
    
    try:
        # Create job ID
        job_counter += 1
        job_id = f"job_{job_counter}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Get or create generator for this API key
        if x_api_key not in generators:
            generators[x_api_key] = DALLE2Generator(api_key=x_api_key)
        gen = generators[x_api_key]
        
        # Generate images (raw mode is now default - no enhancement)
        result = gen.generate_image(
            prompt=request.prompt,
            size=request.size,
            n=request.n,
            enhance_prompt=False  # Always false - raw mode is default
        )
        
        # Process result
        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])
        
        # Format response
        images = []
        for img in result.get("images", []):
            # Convert local path to web-accessible URL
            local_path = img.get("local_path", "")
            filename = Path(local_path).name if local_path else ""
            
            images.append({
                "url": f"/api/images/{filename}" if filename else img.get("url", ""),
                "local_path": local_path,
                "filename": filename,
                "size": request.size
            })
        
        response = GenerateResponse(
            job_id=job_id,
            status="completed",
            prompt=request.prompt,
            enhanced_prompt=result.get("prompt") if request.enhance_prompt else None,
            images=images,
            created_at=datetime.now().isoformat()
        )
        
        # Store job for history
        jobs[job_id] = response.dict()
        
        return response
        
    except Exception as e:
        return GenerateResponse(
            job_id=job_id if 'job_id' in locals() else "error",
            status="failed",
            prompt=request.prompt,
            enhanced_prompt=None,
            images=[],
            created_at=datetime.now().isoformat(),
            error=str(e)
        )

@app.get("/api/images/{filename}")
async def serve_image(filename: str):
    """Serve generated images from local storage"""
    image_path = Path("generated_images") / filename
    
    if not image_path.exists():
        raise HTTPException(status_code=404, detail="Image not found")
    
    return FileResponse(
        path=str(image_path),
        media_type="image/png",
        headers={
            "Cache-Control": "public, max-age=31536000",
            "Access-Control-Allow-Origin": "*"
        }
    )

@app.get("/api/history", response_model=HistoryResponse)
async def get_history(limit: int = 20, offset: int = 0):
    """Get generation history"""
    # Get jobs sorted by creation time (newest first)
    sorted_jobs = sorted(
        jobs.values(),
        key=lambda x: x["created_at"],
        reverse=True
    )
    
    # Paginate
    paginated = sorted_jobs[offset:offset + limit]
    
    return HistoryResponse(
        generations=paginated,
        total=len(jobs)
    )

@app.delete("/api/history")
async def clear_history():
    """Clear generation history"""
    global jobs, job_counter
    jobs = {}
    job_counter = 0
    return {"message": "History cleared"}

@app.get("/api/metadata")
async def get_metadata():
    """Get generation metadata and stats"""
    history_path = Path("generated_images/generation_history.json")
    
    if history_path.exists():
        with open(history_path, 'r') as f:
            history = json.load(f)
            
        # Calculate stats
        total_images = sum(len(gen.get("images", [])) for gen in history)
        
        return {
            "total_generations": len(history),
            "total_images": total_images,
            "history": history[-10:]  # Last 10 generations
        }
    
    return {
        "total_generations": 0,
        "total_images": 0,
        "history": []
    }

@app.post("/api/variations")
async def generate_variations(image_path: str, n: int = 1):
    """Generate variations of an existing image"""
    try:
        gen = get_generator()
        result = gen.generate_variations(
            image_path=image_path,
            n=n,
            size="1024x1024"
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    # Ensure generated_images directory exists
    Path("generated_images").mkdir(exist_ok=True)
    
    print("=" * 50)
    print("DALL-E 2 Backend API")
    print("=" * 50)
    print("Starting server at http://localhost:8000")
    print("API docs at http://localhost:8000/docs")
    print("=" * 50)
    
    # Run server
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )