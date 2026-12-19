from fastapi import APIRouter, HTTPException
import requests, os

router = APIRouter()
API_KEY = os.getenv("GEOAPIFY_API_KEY")



def require_api_key():
    if not API_KEY:
        raise HTTPException(status_code=503, detail="GEOAPIFY_API_KEY is not configured")


@router.get("/")
def reverse(lat: float, lon: float):
    require_api_key()
    url = "https://api.geoapify.com/v1/geocode/reverse"
    params = {"lat": lat, "lon": lon, "format": "json", "apiKey": API_KEY}
    return requests.get(url, params=params).json()
