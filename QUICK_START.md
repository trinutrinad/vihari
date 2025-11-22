# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### Step 2: Setup Database
```bash
# Create database (PostgreSQL must be running)
createdb travel_app_db

# Or using psql:
psql -U postgres -c "CREATE DATABASE travel_app_db;"
```

### Step 3: Configure Environment
Create `.env` file:
```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/travel_app_db
SECRET_KEY=your-super-secret-key-min-32-characters-long
GOOGLE_MAPS_API_KEY=your-key-here  # Optional but recommended
```

### Step 4: Run Migrations
```bash
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### Step 5: Seed Sample Data (Optional)
```bash
python scripts/seed_data.py
```

### Step 6: Start Server
```bash
uvicorn app.main:app --reload
```

### Step 7: Test API
Open browser: http://localhost:8000/docs

## 📝 Quick Test

### Register User
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","password":"test123","full_name":"Test User"}'
```

### Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@test.com&password=test123"
```

Copy the `access_token` from response.

### Create Trip
```bash
curl -X POST "http://localhost:8000/api/trips" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"source_location":"New York","destination_location":"Miami"}'
```

### Search Hotels
```bash
curl -X GET "http://localhost:8000/api/hotels/search?latitude=40.7128&longitude=-74.0060" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 🎯 Next Steps

1. Get API keys (see SETUP_GUIDE.md)
2. Add more sample data
3. Build frontend
4. Deploy to production

For detailed setup, see SETUP_GUIDE.md

