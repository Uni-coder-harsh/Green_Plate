# Green Plate API Documentation

## Overview
Green Plate is a full-stack application that analyzes food images to provide nutritional information, carbon footprint estimates, and sustainability recommendations using Google Vision API and Gemini AI.

## API Endpoints

### 1. Food Analysis
**Endpoint:** `POST /analyze`

**Description:** Analyzes a food image and returns nutritional data and sustainability score.

**Request:**
- **Content-Type:** `multipart/form-data`
- **Parameters:**
  - `file` (required): Image file (JPG, PNG, etc.)

**Response:**
```json
{
  "dish": "Grilled Salmon with Vegetables",
  "nutrition": {
    "calories": 450,
    "protein": 35,
    "carbs": 25,
    "fat": 20
  },
  "carbon_footprint": "2.5 kg CO2e",
  "green_plate_score": 8.5,
  "suggestions": [
    "Great protein source with omega-3 fatty acids",
    "Consider adding more leafy greens for better sustainability"
  ]
}
```

**Status Codes:**
- `200`: Successful analysis
- `400`: Invalid image file
- `500`: Server error during analysis

## Data Models

### Nutrition Object
- `calories` (int): Total calories
- `protein` (float): Grams of protein
- `carbs` (float): Grams of carbohydrates
- `fat` (float): Grams of fat

### Analysis Response
- `dish` (string): Identified dish name
- `nutrition` (Nutrition): Nutrition details
- `carbon_footprint` (string): Estimated carbon footprint
- `green_plate_score` (float): Score from 0-10 (higher is greener)
- `suggestions` (array): Recommendations for sustainability

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid image format"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Error analyzing image with Vision API"
}
```

## Rate Limiting
- No rate limiting implemented (add in production)
- Recommended: 100 requests per minute per client

## Authentication
- Currently public (add API keys in production)

## CORS
- Configured to allow all origins (restrict in production)

## Best Practices

1. **Image Quality**: Provide clear, well-lit images of food
2. **Image Size**: Optimize images before upload (max 4MB recommended)
3. **Error Handling**: Implement retry logic with exponential backoff
4. **Caching**: Cache results for identical images to reduce API calls
