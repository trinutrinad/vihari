# Setup Guide - Travel Companion App

## Quick Start

### 1. Prerequisites Installation

#### Windows:
```powershell
# Install Python 3.9+ from python.org
# Install PostgreSQL from postgresql.org
# Install Redis (optional) from redis.io or use Docker
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3.9 python3-pip python3-venv postgresql postgresql-contrib redis-server
```

#### macOS:
```bash
brew install python@3.9 postgresql redis
```

### 2. Database Setup

```bash
# Create PostgreSQL database
createdb travel_app_db

# Or using psql:
psql -U postgres
CREATE DATABASE travel_app_db;
\q
```

### 3. Project Setup

```bash
# Navigate to project directory
cd E:\New_Python_Project

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root:

```env
# Database Configuration
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/travel_app_db

# JWT Secret Key (Generate a strong random key)
SECRET_KEY=your-super-secret-key-change-this-in-production-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Redis Configuration (Optional)
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# Google Maps API (Required for route planning)
GOOGLE_MAPS_API_KEY=your-google-maps-api-key-here

# Uber API (Optional - for ride services)
UBER_CLIENT_ID=
UBER_CLIENT_SECRET=
UBER_SERVER_TOKEN=

# Zomato API (Optional - for restaurant data)
ZOMATO_API_KEY=

# Swiggy API (Optional - for food delivery)
SWIGGY_API_KEY=

# Currency Exchange API (Optional - for currency conversion)
EXCHANGE_RATE_API_KEY=
EXCHANGE_RATE_API_URL=https://api.exchangerate-api.com/v4/latest

# App Configuration
APP_NAME=Travel Companion App
APP_VERSION=1.0.0
DEBUG=True
ENVIRONMENT=development

# CORS Origins
CORS_ORIGINS=http://localhost:3000,http://localhost:8080,http://localhost:5173
```

### 5. Database Migrations

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 6. Run the Application

```bash
# Development server with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Interactive Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Getting API Keys

### Google Maps API
1. Go to https://console.cloud.google.com/
2. Create a new project or select existing
3. Enable "Maps JavaScript API", "Geocoding API", and "Directions API"
4. Create credentials (API Key)
5. Add the key to your `.env` file

### Exchange Rate API (Free)
1. Go to https://www.exchangerate-api.com/
2. Sign up for free account
3. Get your API key
4. Add to `.env` file

### Zomato API
1. Go to https://developers.zomato.com/api
2. Sign up and get API key
3. Add to `.env` file

## Testing the API

### 1. Register a User
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpassword123",
    "full_name": "Test User",
    "preferred_currency": "USD"
  }'
```

### 2. Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=testpassword123"
```

### 3. Use the Token
```bash
# Get your trips (replace YOUR_TOKEN with the access_token from login)
curl -X GET "http://localhost:8000/api/trips" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── models/              # SQLAlchemy models
│   │   ├── user.py
│   │   ├── trip.py
│   │   ├── hotel.py
│   │   ├── restaurant.py
│   │   ├── attraction.py
│   │   ├── budget_item.py
│   │   └── ...
│   ├── schemas/             # Pydantic schemas
│   │   ├── user.py
│   │   ├── trip.py
│   │   └── ...
│   ├── routes/              # API routes
│   │   ├── auth.py
│   │   ├── trips.py
│   │   ├── hotels.py
│   │   ├── restaurants.py
│   │   ├── attractions.py
│   │   ├── routes.py
│   │   └── budget.py
│   ├── services/            # Business logic
│   │   └── budget_service.py
│   ├── integrations/        # Third-party APIs
│   │   ├── maps.py
│   │   └── currency.py
│   └── utils/               # Utilities
│       ├── security.py
│       ├── distance.py
│       └── dependencies.py
├── alembic/                 # Database migrations
├── requirements.txt
├── README.md
└── .env                     # Environment variables (create this)
```

## Next Steps

1. **Add Sample Data**: Create scripts to populate hotels, restaurants, and attractions
2. **Integrate More APIs**: Add Uber, Swiggy, Zomato integrations
3. **Add ATM & Currency Exchange**: Implement location-based searches
4. **Build Frontend**: Create React Native or web frontend
5. **Add Testing**: Write unit and integration tests
6. **Deploy**: Deploy to cloud (AWS, Heroku, etc.)

## Troubleshooting

### Database Connection Error
- Check PostgreSQL is running: `pg_isready`
- Verify DATABASE_URL in `.env` is correct
- Ensure database exists: `psql -l`

### Import Errors
- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### Port Already in Use
- Change port: `uvicorn app.main:app --port 8001`
- Or kill process using port 8000

### API Key Errors
- Verify API keys are correct in `.env`
- Check API quotas and limits
- Some features will work with fallbacks if APIs are not configured

