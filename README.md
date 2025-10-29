# Financial Assets API

A FastAPI application for managing financial assets with Google Firebase as the backend database.

## Features

- **CRUD Operations**: Create, Read, Update, and Delete financial assets
- **Asset Types**: Support for stocks, bonds, crypto, real estate, commodities, cash, and other asset types
- **Firebase Integration**: Uses Google Firestore for data persistence
- **Data Validation**: Comprehensive input validation using Pydantic models
- **Error Handling**: Proper error handling and HTTP status codes
- **Portfolio Summary**: Calculate total portfolio value
- **Type Filtering**: Filter assets by type

## Prerequisites

- Python 3.8+
- Google Firebase project with Firestore enabled
- Firebase service account key

## Setup

### 1. Clone and Navigate to Project

```bash
cd /Users/daniel.dunning/python/assets
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Firebase Setup

1. Go to the [Firebase Console](https://console.firebase.google.com/)
2. Create a new project or select an existing one
3. Enable Firestore Database
4. Go to Project Settings > Service Accounts
5. Generate a new private key (JSON format)
6. Save the JSON file as `firebase-key.json` in the project root

### 4. Environment Configuration

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Update the `.env` file with your Firebase configuration:
   ```env
   FIREBASE_CREDENTIALS_PATH=firebase-key.json
   FIREBASE_DATABASE_URL=https://your-project-id-default-rtdb.firebaseio.com/
   HOST=0.0.0.0
   PORT=8000
   ```

## Running the Application

### Development Mode

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### API Documentation

Once running, you can access:
- **Interactive API docs**: `http://localhost:8000/docs`
- **ReDoc documentation**: `http://localhost:8000/redoc`

## API Endpoints

### Health Check
- `GET /` - Health check endpoint

### Assets Management
- `POST /assets` - Create a new asset
- `GET /assets` - Get all assets
- `GET /assets/{asset_id}` - Get a specific asset
- `PUT /assets/{asset_id}` - Update an asset
- `DELETE /assets/{asset_id}` - Delete an asset

### Filtering and Summary
- `GET /assets/type/{asset_type}` - Get assets by type
- `GET /assets/summary/total-value` - Get total portfolio value

## Asset Model

Each asset has the following fields:

- `name` (string, required): Name of the asset
- `type` (string, required): One of: "stock", "bond", "crypto", "real_estate", "commodity", "cash", "other"
- `value` (float, required): Current value in USD (must be positive)
- `id` (string, auto-generated): Unique identifier
- `created_at` (datetime, auto-generated): Creation timestamp
- `updated_at` (datetime, auto-generated): Last update timestamp

## Usage Examples

### Create an Asset

```bash
curl -X POST "http://localhost:8000/assets" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Apple Stock",
       "type": "stock",
       "value": 15000.50
     }'
```

### Get All Assets

```bash
curl -X GET "http://localhost:8000/assets"
```

### Update an Asset

```bash
curl -X PUT "http://localhost:8000/assets/{asset_id}" \
     -H "Content-Type: application/json" \
     -d '{
       "value": 16000.75
     }'
```

### Get Assets by Type

```bash
curl -X GET "http://localhost:8000/assets/type/stock"
```

### Get Total Portfolio Value

```bash
curl -X GET "http://localhost:8000/assets/summary/total-value"
```

### Delete an Asset

```bash
curl -X DELETE "http://localhost:8000/assets/{asset_id}"
```

## Response Format

All API responses follow this format:

```json
{
  "success": true,
  "message": "Operation completed successfully",
  "data": { ... }
}
```

For list endpoints:

```json
{
  "success": true,
  "message": "Assets retrieved successfully",
  "data": [...],
  "total": 5
}
```

## Error Handling

The API provides comprehensive error handling:

- **400 Bad Request**: Invalid input data
- **404 Not Found**: Asset not found
- **422 Unprocessable Entity**: Validation errors
- **500 Internal Server Error**: Server-side errors

Error responses include detailed messages:

```json
{
  "success": false,
  "message": "Asset with ID xyz not found",
  "detail": "Additional error details"
}
```

## Supported Asset Types

- `stock`: Stocks and equities
- `bond`: Bonds and fixed-income securities
- `crypto`: Cryptocurrencies
- `real_estate`: Real estate investments
- `commodity`: Commodities (gold, oil, etc.)
- `cash`: Cash and cash equivalents
- `other`: Other asset types

## Development

### Project Structure

```
/
├── main.py              # FastAPI application
├── models.py            # Pydantic models
├── asset_service.py     # Business logic layer
├── firebase_config.py   # Firebase configuration
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables
├── .gitignore          # Git ignore file
└── README.md           # This file
```

### Adding New Features

1. Update models in `models.py` if needed
2. Add business logic to `asset_service.py`
3. Create new endpoints in `main.py`
4. Update this README with new functionality

## Security Considerations

- Keep your Firebase service account key (`firebase-key.json`) secure
- Don't commit credentials to version control
- Consider implementing authentication for production use
- Use HTTPS in production environments

## Troubleshooting

### Common Issues

1. **Firebase credentials not found**
   - Ensure `firebase-key.json` exists in the project root
   - Check the path in your `.env` file

2. **Permission denied errors**
   - Verify Firestore rules in Firebase Console
   - Ensure service account has proper permissions

3. **Import errors**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Verify you're using the correct Python environment

## License

This project is provided as-is for educational and development purposes.