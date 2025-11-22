# Travel Companion App

A comprehensive travel companion application that provides all essential services for travelers in a single platform.

## Features

- 🗺️ Route Planning (Source to Destination)
- 🏨 Hotel Search and Booking
- 🍽️ Restaurant Discovery
- 🎯 Tourist Attractions & Sightseeing
- 🚗 Ride Services Integration (Uber, etc.)
- 🍕 Food Delivery Services (Swiggy, Zomato)
- 🏧 ATM Locator
- 💱 Currency Converter
- 💰 Budget Estimation and Tracking

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Cache**: Redis
- **Authentication**: JWT

## Setup Instructions

### Prerequisites

- Python 3.9 or higher
- PostgreSQL 14+
- Redis 6+ (optional but recommended)

### Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file from `.env.example`:
   ```bash
   cp .env.example .env
   ```

6. Update `.env` file with your API keys and database credentials

7. Set up the database:
   ```bash
   # Create database
   createdb travel_app_db

   # Run migrations
   alembic upgrade head
   ```

8. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   ├── routes/              # API routes
│   ├── services/            # Business logic
│   ├── utils/               # Utility functions
│   └── integrations/        # Third-party API integrations
├── alembic/                 # Database migrations
├── tests/                   # Test files
├── requirements.txt
├── .env.example
└── README.md
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user

### Routes
- `POST /api/routes/plan` - Plan route from source to destination

### Hotels
- `GET /api/hotels/search` - Search hotels
- `GET /api/hotels/{hotel_id}` - Get hotel details

### Restaurants
- `GET /api/restaurants/search` - Search restaurants
- `GET /api/restaurants/{restaurant_id}` - Get restaurant details

### Attractions
- `GET /api/attractions/search` - Search attractions
- `GET /api/attractions/{attraction_id}` - Get attraction details

### Budget
- `POST /api/budget/estimate` - Estimate trip budget
- `GET /api/budget/{trip_id}` - Get trip budget

## Development

See `PROJECT_DOCUMENTATION.md` for detailed documentation.

## License

MIT

