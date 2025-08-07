import asyncio
import os
import openai
from typing import Dict
from urllib.parse import urlparse, urljoin

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI(title="Soup Information Agent API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


class SoupInfoRequest(BaseModel):
    query: str
    info_type: str = "general_info"


class SoupInfoResponse(BaseModel):
    information: str
    soup_type: str
    origin: str
    difficulty: str


@app.get("/")
async def root():
    """Serve the main HTML page"""
    return FileResponse("static/index.html")


def create_client():
    try:
        llm_router_url = os.getenv("LLM_ROUTER_URL")
        if not llm_router_url:
            raise ValueError("LLM_ROUTER_URL environment variable not set")
        
        base_url = urlparse(llm_router_url).geturl()
        full_url = urljoin(base_url, "openai/")
        
        with open("/etc/llm-router/api-key", "r") as f:
            api_key = f.read().strip()
        
        return openai.OpenAI(
            base_url=full_url,
            api_key=api_key,
        )
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="API key file not found at /etc/llm-router/api-key")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create LLM client: {str(e)}")


@app.post("/soup-info", response_model=SoupInfoResponse)
async def get_soup_info(request: SoupInfoRequest) -> Dict:
    """
    Provide information about soups using LLM
    """
    try:
        print(f"Getting soup information for: {request.query}")
        
        # Generate soup information using LLM
        soup_info = await generate_soup_info(request.query, request.info_type)
        
        return soup_info

    except Exception as e:
        print(f"Error getting soup information: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


async def generate_soup_info(query: str, info_type: str) -> Dict:
    """
    Generate soup information using LLM API
    """
    # Create prompt based on info type
    if info_type == "recipe":
        prompt = f"Provide a detailed recipe for {query}. Include ingredients list and step-by-step cooking instructions. Format the response in markdown."
    elif info_type == "nutrition":
        prompt = f"Provide detailed nutritional information for {query}. Include calories, macronutrients, vitamins, minerals, and health benefits. Format the response in markdown."
    else:  # general_info
        prompt = f"Provide comprehensive information about {query}. Include its origin, key characteristics, cultural significance, and interesting facts. Format the response in markdown."
    
    try:
        response = create_client().chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
        )
        
        information = response.choices[0].message.content
        
        # Extract soup details using another LLM call
        details_prompt = f"Based on this soup: '{query}', provide just the soup type name, origin country/region, and cooking difficulty (Easy/Medium/Hard). Format as: Type: [name], Origin: [location], Difficulty: [level]"
        
        details_response = create_client().chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": details_prompt}],
        )
        
        details_text = details_response.choices[0].message.content
        
        # Parse the details (robust parsing)
        soup_type = "Unknown"
        origin = "Various"
        difficulty = "Medium"
        
        if details_text and "Type:" in details_text:
            try:
                soup_type = details_text.split("Type:")[1].split(",")[0].strip()
            except (IndexError, AttributeError):
                pass
        
        if details_text and "Origin:" in details_text:
            try:
                origin = details_text.split("Origin:")[1].split(",")[0].strip()
            except (IndexError, AttributeError):
                pass
        
        if details_text and "Difficulty:" in details_text:
            try:
                difficulty = details_text.split("Difficulty:")[1].strip()
            except (IndexError, AttributeError):
                pass
        
        return {
            "information": information,
            "soup_type": soup_type,
            "origin": origin,
            "difficulty": difficulty
        }
        
    except Exception as e:
        # Fallback response if LLM fails
        return {
            "information": f"I apologize, but I'm unable to generate information about '{query}' at the moment. Please try again later.",
            "soup_type": "Unknown",
            "origin": "Various",
            "difficulty": "Unknown"
        }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Soup Information Agent",
        "info_types": ["general_info", "recipe", "nutrition"],
        "llm_powered": True
    }


if __name__ == "__main__":
    import uvicorn

    print("Starting Soup Information Agent Server...")
    print("Ready to provide information about soups!")
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
