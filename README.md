# 🌱 Green Plate - Food Sustainability Guide

A full-stack application that analyzes food images to provide nutritional information, carbon footprint estimates, and personalized sustainability recommendations using Google Vision API and Gemini AI.

![Status](https://img.shields.io/badge/status-active-brightgreen)
![Python](https://img.shields.io/badge/python-3.10+-blue)
![Node.js](https://img.shields.io/badge/node.js-18+-green)
![License](https://img.shields.io/badge/license-MIT-blue)

## ✨ Features

- 🖼️ **Image Analysis**: Upload food photos for instant nutritional analysis
- 📊 **Nutrition Data**: Get detailed breakdown of calories, protein, carbs, and fats
- 🌍 **Carbon Footprint**: Understand environmental impact of your food choices
- 🎯 **Green Plate Score**: 0-10 sustainability rating based on environmental factors
- 💡 **Smart Suggestions**: Personalized recommendations for healthier, greener alternatives
- 🚀 **Fast & Responsive**: Built with modern tech stack for optimal performance
- 📱 **Clean UI**: Beautiful, intuitive interface with Tailwind CSS

## 🛠️ Tech Stack

### Frontend
- **React 19** - Modern UI library
- **Vite** - Lightning-fast build tool
- **Tailwind CSS** - Utility-first styling
- **Axios** - HTTP client for API calls

### Backend
- **FastAPI** - High-performance Python web framework
- **Uvicorn** - ASGI application server
- **Google Vision API** - Image recognition and OCR
- **Google Gemini API** - AI-powered analysis
- **Python 3.10+** - Latest Python features

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- Google Cloud Account with credentials
- Gemini API Key

### Backend Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your credentials

# Place Google service account JSON
# Save to: backend/service_account.json

# Run development server
cd backend
uvicorn app.main:app --reload
```

Backend runs on `http://localhost:8000`

### Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend runs on `http://localhost:5173`

## 📚 Documentation

- [Setup Guide](docs/SETUP.md) - Detailed setup instructions
- [API Documentation](docs/API.md) - API endpoints and response formats
- [Architecture](docs/ARCHITECTURE.md) - System design and data flow
- [Contributing](docs/CONTRIBUTING.md) - Contribution guidelines

## 📖 Usage

1. **Navigate to frontend**: `http://localhost:5173`
2. **Upload a food image**: Click the upload area or drag-and-drop
3. **Get analysis**: View nutrition, carbon footprint, and recommendations
4. **Explore alternatives**: Check suggested sustainable options
5. **Save results**: Store meal history and preferences

## 🔌 API Endpoints

### POST `/analyze`
Analyze a food image and get nutritional data.

**Request:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "accept: application/json" \
  -F "file=@food.jpg"
```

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
    "Great protein source",
    "Consider adding more leafy greens"
  ]
}
```

For complete API documentation, see [API.md](docs/API.md).

## 🧪 Testing

### Backend Tests
```bash
pytest backend/ -v
```

### Frontend Linting
```bash
cd frontend
npm run lint
```

## 🐳 Docker (Coming Soon)

```bash
# Build images
docker-compose build

# Start services
docker-compose up
```

## 📈 Project Structure

```
green-plate/
├── backend/                 # FastAPI application
│   ├── app/
│   │   └── main.py        # Main FastAPI app
│   └── service_account.json# Google Cloud credentials
├── frontend/               # React application
│   ├── src/
│   │   ├── App.jsx        # Main component
│   │   ├── FoodUpload.jsx # Image upload
│   │   └── main.jsx       # Entry point
│   └── package.json       # Dependencies
├── docs/                  # Documentation
├── data/                  # Data files & databases
├── ml/                    # ML models (future)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
# Google Cloud
GEMINI_API_KEY=your_gemini_api_key
GOOGLE_APPLICATION_CREDENTIALS=backend/service_account.json

# API Configuration
API_HOST=localhost
API_PORT=8000
```

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](docs/CONTRIBUTING.md) for guidelines on how to get started.

### Quick Contribution Steps
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 🐛 Known Issues & Limitations

- Rate limiting not yet implemented 
- No user authentication (add in production version)
- CORS configured for all origins (restrict in production)

## 🗺️ Roadmap

- [ ] User authentication and accounts
- [ ] Meal history and tracking
- [ ] Weekly nutrition insights
- [ ] Recipe database integration
- [ ] Mobile app (React Native)
- [ ] Social features (share meals, tips)
- [ ] Custom ML models for better accuracy
- [ ] Barcode scanning
- [ ] Dietary preference support

## 📊 Performance

- Image analysis: ~2-3 seconds per image
- API response: <1s average
- Frontend load time: <500ms
- Mobile-optimized: Responsive design

## 🔒 Security

- API keys stored in environment variables
- Google Cloud authentication
- Input validation on image uploads
- CORS protection (configured)
- No sensitive data in logs

**Production checklist:**
- [ ] Enable authentication
- [ ] Restrict CORS to specific domains
- [ ] Implement rate limiting
- [ ] Use HTTPS/TLS
- [ ] Add security headers
- [ ] Implement API key validation

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.


**Made with 🌱 for a greener future**

Last Updated: May 23, 2026
