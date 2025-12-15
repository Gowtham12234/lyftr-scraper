from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from datetime import datetime
from app.scraper.static import static_scrape
from app.scraper.js import js_scrape
from app.scraper.utils import is_valid_url

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/scrape")
async def scrape(payload: dict):
    url = payload.get("url")

    if not is_valid_url(url):
        return JSONResponse(
            status_code=400,
            content={"error": "Invalid URL. Only http(s) URLs allowed."}
        )

    errors = []
    interactions = {"clicks": [], "scrolls": 0, "pages": []}

    try:
        result = static_scrape(url, interactions)
        if result["meta"]["textLength"] < 500:
            raise ValueError("Static content insufficient")
        strategy = "static"
    except Exception as e:
        errors.append({"message": str(e), "phase": "static"})
        result, interactions = await js_scrape(url)
        strategy = "js"

    return {
        "result": {
            "url": url,
            "scrapedAt": datetime.utcnow().isoformat() + "Z",
            "meta": result["meta"],
            "sections": result["sections"],
            "interactions": interactions,
            "errors": errors,
            "strategy": strategy
        }
    }
