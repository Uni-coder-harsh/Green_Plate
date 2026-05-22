# Setup Guide

## Prerequisites
- Python 3.10+
- Node.js 18+
- Google Cloud Account with Vision API enabled
- Gemini API Key

## Backend Setup

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Environment Configuration
Create a `.env` file in the root directory:
```
GEMINI_API_KEY=your_gemini_api_key_here
GOOGLE_APPLICATION_CREDENTIALS=backend/service_account.json
```

### 3. Google Cloud Service Account
1. Download your service account JSON from Google Cloud Console
2. Place it at `backend/service_account.json`
3. Ensure the service account has Vision API permissions

### 4. Run Backend
```bash
cd backend
uvicorn app.main:app --reload
```
Backend runs on `http://localhost:8000`

## Frontend Setup

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Development Server
```bash
npm run dev
```
Frontend runs on `http://localhost:5173`

### 3. Build for Production
```bash
npm run build
```

## Testing

### Backend Tests
```bash
pytest backend/
```

### Frontend Linting
```bash
cd frontend
npm run lint
```

## Deployment

### Backend
```bash
cd backend
gunicorn -w 4 -b 0.0.0.0:8000 app.main:app
```

### Frontend
```bash
cd frontend
npm run build
# Deploy dist/ folder to static hosting
```

## Troubleshooting

- **Vision API Error**: Ensure service account JSON is correctly placed and has proper permissions
- **Gemini API Error**: Verify GEMINI_API_KEY is set correctly in .env
- **CORS Issues**: Check that backend CORS middleware is configured for your frontend URL
- **Port Already in Use**: Change ports with `--port` flag for uvicorn or vite
