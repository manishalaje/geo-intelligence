from fastapi import APIRouter, HTTPException
import requests, os

router = APIRouter()
API_KEY = os.getenv("GEOAPIFY_API_KEY")



def require_api_key():
    if not API_KEY:
        raise HTTPException(status_code=503, detail="GEOAPIFY_API_KEY is not configured")


@router.get("/")
def isochrone(lat: float, lon: float, mode: str = "drive", time: int = 600):
    require_api_key()
    url = "https://api.geoapify.com/v1/isoline"
    params = {
        "lat": lat,
        "lon": lon,
        "type": "time",
        "mode": mode,
        "range": time,
        "apiKey": API_KEY,
    }
    return requests.get(url, params=params).json()
