# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React/Vite)                   │
│                                                             │
│  - Image Upload Component (FoodUpload.jsx)                 │
│  - Tailwind CSS UI                                         │
│  - Axios for API calls                                     │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP/REST API
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  Backend (FastAPI)                          │
│                                                             │
│  - CORS Middleware                                         │
│  - /analyze endpoint                                       │
│  - Image processing pipeline                               │
└────────┬──────────────────────────────────────┬─────────────┘
         │                                      │
         ▼                                      ▼
    ┌─────────────┐              ┌──────────────────────┐
    │ Google      │              │ Google Gemini API    │
    │ Vision API  │              │ (Generative AI)      │
    │ (Labels +   │              │ (Analysis +          │
    │  OCR Text)  │              │  Recommendations)    │
    └─────────────┘              └──────────────────────┘
         │                                      │
         └──────────────────┬───────────────────┘
                            │
                            ▼
                  ┌────────────────────┐
                  │  Analysis Result   │
                  │  - Nutrition Data  │
                  │  - Carbon Impact   │
                  │  - Green Score     │
                  │  - Suggestions     │
                  └────────────────────┘
```

## Component Structure

### Frontend (`/frontend`)
- **App.jsx**: Main React component
- **FoodUpload.jsx**: Image upload and form handling
- **App.css / index.css**: Styling
- **Vite Config**: Build and dev server configuration
- **Tailwind Config**: Utility-first CSS framework setup

### Backend (`/backend`)
- **main.py**: FastAPI application entry point
  - Environment setup
  - Google Cloud authentication
  - API endpoints
  - CORS configuration

### Data (`/data`)
- **food_db.csv**: Food reference database (optional)

### ML (`/ml`)
- Placeholder for future machine learning models
- Could include custom nutrition models
- Could include carbon footprint predictor

## Data Flow

1. **User uploads image** → Frontend captures image
2. **Image sent to backend** → Multipart form data via HTTP POST
3. **Vision API processes** → Extracts labels and OCR text
4. **Gemini AI analyzes** → Creates nutritional estimate and sustainability score
5. **Response sent to frontend** → Display results to user

## Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | React 19 | UI framework |
| Frontend Build | Vite 7 | Fast development and production builds |
| Frontend Styling | Tailwind CSS 3 | Utility-first CSS |
| Backend | FastAPI | Python web framework |
| Backend Server | Uvicorn | ASGI server |
| APIs | Google Vision | Image analysis (labels, OCR) |
| APIs | Google Gemini | Generative AI for analysis |
| HTTP Client | httpx | Async HTTP requests |
| Environment | python-dotenv | Environment variable management |

## Security Considerations

1. **API Keys**: Store in `.env` file (not in version control)
2. **CORS**: Restrict to specific origins in production
3. **Rate Limiting**: Implement per-client limits
4. **Input Validation**: Validate image format and size
5. **Error Handling**: Avoid exposing sensitive information in errors

## Scalability

- **Containerization**: Use Docker for consistent deployment
- **Load Balancing**: Deploy multiple backend instances
- **Caching**: Cache API responses for identical images
- **Queue System**: Use Celery for async image processing
- **CDN**: Serve frontend from CDN

## Future Enhancements

1. User accounts and history
2. Saved meal preferences
3. Weekly nutrition tracking
4. Integration with recipes database
5. Mobile app (React Native)
6. Social features (share meals, tips)
