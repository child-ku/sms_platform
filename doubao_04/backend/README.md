# SMS Platform Backend

Backend API for SMS Platform built with Python and FastAPI.

## Features

- FastAPI framework for high-performance APIs
- Automatic API documentation (Swagger UI and ReDoc)
- Pydantic for data validation
- Uvicorn ASGI server
- SQLite database for data persistence
- SMS platform management CRUD operations

## Project Structure

```
backend/
├── app/
│   ├── main.py          # Main application file with API endpoints
│   ├── database.py      # Database configuration and session management
│   ├── models.py        # Database models
│   ├── schemas.py       # Pydantic schemas for data validation
│   └── crud.py          # CRUD operations for database
├── tests/               # Test files
├── venv/                # Virtual environment
├── requirements.txt     # Project dependencies
├── start.py             # Application startup script
└── README.md            # Project documentation
```

## Installation

1. **Create and activate virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the development server using startup script:**
   ```bash
   python start.py
   ```

   Or using uvicorn directly:
   ```bash
   uvicorn app.main:app --reload
   ```

2. **Access the application:**
   - API Base URL: `http://localhost:8004`
   - Swagger UI: `http://localhost:8004/docs`
   - ReDoc: `http://localhost:8004/redoc`

## API Endpoints

### SMS Platform Management

- `GET /sms-platforms` - 获取短信平台列表（支持分页和搜索）
- `GET /sms-platforms/{platform_id}` - 获取短信平台详情
- `POST /sms-platforms` - 创建短信平台
- `PUT /sms-platforms/{platform_id}` - 更新短信平台
- `DELETE /sms-platforms/{platform_id}` - 删除短信平台

### Other Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check endpoint

## Database

The application uses SQLite database, which is a file-based database that doesn't require a separate server.

- Database file: `./sms_platform.db`
- The database will be created automatically when the application starts if it doesn't exist.

## Testing

Run the tests using pytest:
```bash
pytest
```

## License

MIT
