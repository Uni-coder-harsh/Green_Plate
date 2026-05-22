# File: backend/app/main.py
import os
import json
import logging
import subprocess
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from google.cloud import vision
from google.oauth2 import service_account
import httpx

# ----------------------
# Setup logging
# ----------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("green_plate")

# ----------------------
# Load environment
# ----------------------
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
cred_path_env = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

if not GEMINI_API_KEY or not cred_path_env:
    logger.error("Missing GEMINI_API_KEY or GOOGLE_APPLICATION_CREDENTIALS in .env")
    raise Exception("Please set GEMINI_API_KEY and GOOGLE_APPLICATION_CREDENTIALS in .env")

# Fix path relative to main.py
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
GOOGLE_APPLICATION_CREDENTIALS = os.path.join(PROJECT_ROOT, cred_path_env)

if not os.path.exists(GOOGLE_APPLICATION_CREDENTIALS):
    logger.error(f"Service account file not found: {GOOGLE_APPLICATION_CREDENTIALS}")
    raise FileNotFoundError(f"Service account file not found: {GOOGLE_APPLICATION_CREDENTIALS}")

# ----------------------
# Setup Vision client
# ----------------------
credentials = service_account.Credentials.from_service_account_file(
    GOOGLE_APPLICATION_CREDENTIALS
)
vision_client = vision.ImageAnnotatorClient(credentials=credentials)

# ----------------------
# FastAPI setup
# ----------------------
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------
# Helper functions
# ----------------------
async def analyze_with_gemini(vision_labels, ocr_texts):
    """Call Google Gemini API for food analysis."""
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    prompt = (
        "You are a nutrition and sustainability expert. "
        "Use the following info to identify the dish or packaged food, "
        "estimate nutrition, carbon footprint, and give a green plate score.\n"
        f"Vision Labels: {vision_labels}\n"
        f"OCR Texts: {ocr_texts}\n\n"
        "Rules:\n"
        "1. Use OCR text to detect brand/product names first (e.g., 'Lay's Chips').\n"
        "2. Use labels to supplement ingredients/type of food.\n"
        "3. Return structured JSON ONLY:\n"
        "{\n"
        '  "dish": "Dish Name",\n'
        '  "nutrition": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0},\n'
        '  "carbon_footprint": "",\n'
        '  "green_plate_score": 0,\n'
        '  "suggestions": ["..."]\n'
        "}\n"
        "4. If unsure, provide fallback nutrition/carbon info."
    )

    headers = {"Content-Type": "application/json", "X-goog-api-key": GEMINI_API_KEY}
    data = {"contents": [{"parts": [{"text": prompt}]}]}

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(url, headers=headers, json=data)
            resp.raise_for_status()
            content = resp.json()
            logger.info(f"Gemini raw response: {json.dumps(content, indent=2)}")

            # Proper parsing of Gemini JSON
            text_output = "{}"
            try:
                candidates = content.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        text_output = parts[0].get("text", "{}")
                        # Strip ```json``` fences if present
                        text_output = text_output.strip().strip("```json").strip("```").strip()
                parsed = json.loads(text_output)
                return parsed
            except Exception as e:
                logger.error(f"Failed to parse Gemini JSON: {e}")
                logger.debug(f"Gemini content that failed: {text_output}")
                return None

    except Exception as e:
        logger.error(f"Gemini AI request failed: {e}")
        return None

def analyze_with_ollama(vision_labels, ocr_texts):
    """Offline fallback using Ollama CLI."""
    prompt = (
        "\nYou are a nutrition and sustainability expert. Use the following info to identify the dish or packaged food,\n"
        f"estimate nutrition, carbon footprint, and give a green plate score.\n"
        f"Vision Labels: {vision_labels}\n"
        f"OCR Texts: {ocr_texts}\n\n"
        "Rules:\n"
        "1. Use OCR text to detect brand/product names first (e.g., 'Lay's Chips').\n"
        "2. Use labels to supplement ingredients/type of food.\n"
        "3. Return structured JSON ONLY:\n"
        "{\n"
        '  "dish": "Dish Name",\n'
        '  "nutrition": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0},\n'
        '  "carbon_footprint": "",\n'
        '  "green_plate_score": 0,\n'
        '  "suggestions": ["..."]\n'
        "}\n"
        "4. If unsure, provide fallback nutrition/carbon info."
    )
    try:
        result = subprocess.run(
            ["ollama", "run", "green-plate", "--json", "--prompt", prompt],
            capture_output=True,
            text=True,
            check=True
        )
        return json.loads(result.stdout)
    except Exception as e:
        logger.error(f"Ollama fallback failed: {e}")
        logger.debug(f"Ollama output: {getattr(result, 'stdout', '')}")
        return None

def get_fallback():
    """Return a basic fallback structure."""
    return {
        "dish": "Food",
        "nutrition": {"calories": 250, "protein": 10, "carbs": 20, "fat": 8},
        "carbon_footprint": "Medium",
        "green_plate_score": 70,
        "suggestions": ["Could not get detailed AI analysis, using fallback estimates."]
    }

def extract_labels_and_texts(file_bytes):
    """Use Google Vision API to get labels + OCR texts."""
    image = vision.Image(content=file_bytes)
    labels = vision_client.label_detection(image=image).label_annotations
    texts = vision_client.text_detection(image=image).text_annotations

    vision_labels = [l.description for l in labels]
    ocr_texts = [t.description for t in texts]

    logger.info(f"Vision Labels: {vision_labels}")
    logger.info(f"OCR Texts: {ocr_texts}")

    return vision_labels, ocr_texts

# ----------------------
# API endpoint
# ----------------------
@app.post("/api/analyze")
async def analyze_food(file: UploadFile = File(...)):
    file_bytes = await file.read()
    vision_labels, ocr_texts = extract_labels_and_texts(file_bytes)

    # 1️⃣ Try Gemini
    result = await analyze_with_gemini(vision_labels, ocr_texts)
    if result:
        logger.info("Gemini analysis succeeded")
        return {**result, "vision_labels": vision_labels, "vision_texts": ocr_texts}

    # 2️⃣ Try Ollama fallback
    result = analyze_with_ollama(vision_labels, ocr_texts)
    if result:
        logger.info("Ollama fallback succeeded")
        return {**result, "vision_labels": vision_labels, "vision_texts": ocr_texts}

    # 3️⃣ Use basic fallback
    logger.warning("Using fallback structured data")
    return {**get_fallback(), "vision_labels": vision_labels, "vision_texts": ocr_texts}
