# BFHL REST API - Chitkara University Qualifier 1

A production-ready REST API built with Python Flask that implements mathematical and AI operations.

**Qualifier:** Chitkara University 2026 | Class of 2027  
**Date:** 10 Feb 2026  
**Time Limit:** 120 minutes

---

## 📋 Features

✅ Two REST APIs:
- `POST /bfhl` - Process mathematical and AI operations
- `GET /health` - Health check endpoint

✅ Operations Supported:
- **fibonacci** - Generate Fibonacci series up to N terms
- **prime** - Filter prime numbers from array
- **lcm** - Calculate Least Common Multiple
- **hcf** - Calculate Highest Common Factor (GCD)
- **AI** - Integration with Google Gemini API

✅ Production Features:
- Robust input validation
- Comprehensive error handling
- Security measures (CORS enabled)
- Proper HTTP status codes
- Graceful error responses
- Logging support
- Environment variable management
- Deployment-ready configuration

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- pip
- Google Gemini API Key (free)

### 2. Setup

```bash
# Clone or navigate to project directory
cd Bajaj

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your details
# Add your Chitkara email and Gemini API key
```

**To get Google Gemini API Key:**
1. Visit https://aistudio.google.com
2. Sign in with your Google account
3. Click "Get API Key"
4. Create a new API key
5. Copy and paste it in `.env`

### 4. Run Locally

```bash
python bajaj.py
```

Server runs on `http://localhost:5000`

---

## 📡 API Documentation

### GET /health

Health check endpoint to verify API is operational.

**Request:**
```bash
GET http://localhost:5000/health
```

**Response (200 OK):**
```json
{
  "is_success": true,
  "official_email": "your_email@chitkara.edu.in"
}
```

---

### POST /bfhl

Main API endpoint. Request must contain exactly ONE operation.

**Base URL:** `http://localhost:5000/bfhl`

---

#### 1. Fibonacci Series

**Request:**
```json
{
  "fibonacci": 7
}
```

**Response (200 OK):**
```json
{
  "is_success": true,
  "official_email": "your_email@chitkara.edu.in",
  "data": [0, 1, 1, 2, 3, 5, 8]
}
```

**Errors:**
- Non-integer input → 400 Bad Request
- Negative input → 400 Bad Request

---

#### 2. Prime Numbers Filter

**Request:**
```json
{
  "prime": [2, 4, 7, 9, 11]
}
```

**Response (200 OK):**
```json
{
  "is_success": true,
  "official_email": "your_email@chitkara.edu.in",
  "data": [2, 7, 11]
}
```

**Errors:**
- Non-array input → 400 Bad Request
- Non-integer elements → 400 Bad Request
- Empty array → Accepted (returns empty array)

---

#### 3. Least Common Multiple (LCM)

**Request:**
```json
{
  "lcm": [12, 18, 24]
}
```

**Response (200 OK):**
```json
{
  "is_success": true,
  "official_email": "your_email@chitkara.edu.in",
  "data": 72
}
```

**Errors:**
- Non-array input → 400 Bad Request
- Non-positive integers → 400 Bad Request
- Empty array → 400 Bad Request

---

#### 4. Highest Common Factor (HCF/GCD)

**Request:**
```json
{
  "hcf": [24, 36, 60]
}
```

**Response (200 OK):**
```json
{
  "is_success": true,
  "official_email": "your_email@chitkara.edu.in",
  "data": 12
}
```

**Errors:**
- Non-array input → 400 Bad Request
- Non-positive integers → 400 Bad Request
- Empty array → 400 Bad Request

---

#### 5. AI Query (Google Gemini)

**Request:**
```json
{
  "AI": "What is the capital city of Maharashtra?"
}
```

**Response (200 OK):**
```json
{
  "is_success": true,
  "official_email": "your_email@chitkara.edu.in",
  "data": "Mumbai"
}
```

**Errors:**
- Non-string input → 400 Bad Request
- Empty string → 400 Bad Request
- API key not configured → Returns error response
- API failure → Returns error response

---

## 🔒 Security Features

- **CORS Enabled:** Allows cross-origin requests
- **Input Validation:** All inputs strictly validated
- **Type Checking:** Type safety for all operations
- **Error Handling:** No stack traces exposed
- **Logging:** Request/error logging for monitoring
- **Environment Secrets:** API keys in environment variables
- **Boundary Checks:** Input boundary validation

---

## 🧪 Testing the API

### Using cURL

```bash
# Test Fibonacci
curl -X POST http://localhost:5000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"fibonacci": 7}'

# Test Prime
curl -X POST http://localhost:5000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"prime": [2, 4, 7, 9, 11]}'

# Test LCM
curl -X POST http://localhost:5000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"lcm": [12, 18, 24]}'

# Test HCF
curl -X POST http://localhost:5000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"hcf": [24, 36, 60]}'

# Test AI
curl -X POST http://localhost:5000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"AI": "What is 2+2?"}'

# Test Health
curl http://localhost:5000/health
```

### Using Python

```python
import requests

BASE_URL = "http://localhost:5000"

# Test Fibonacci
response = requests.post(
    f"{BASE_URL}/bfhl",
    json={"fibonacci": 7}
)
print(response.json())

# Test Health
response = requests.get(f"{BASE_URL}/health")
print(response.json())
```

### Using Postman

1. Create new POST request to `http://localhost:5000/bfhl`
2. Set Header: `Content-Type: application/json`
3. Set Body (raw JSON):
   ```json
   {"fibonacci": 7}
   ```
4. Send and check response

---

## 📦 Deployment

### Option 1: Vercel

1. Push code to GitHub (make repository public)
2. Go to https://vercel.com
3. Click "New Project" → "Import repository"
4. Select your repository
5. Configure environment variables in Project Settings:
   - `OFFICIAL_EMAIL`
   - `GEMINI_API_KEY`
6. Click "Deploy"
7. Copy the deployment URL

### Option 2: Railway

1. Push code to GitHub (make repository public)
2. Go to https://railway.app
3. Click "New Project" → "Deploy from GitHub"
4. Select your repository
5. Set environment variables:
   - `OFFICIAL_EMAIL`
   - `GEMINI_API_KEY`
6. Click "Deploy"
7. Copy the public URL

### Option 3: Render

1. Push code to GitHub (make repository public)
2. Go to https://render.com
3. Click "New +" → "Web Service"
4. Select your repository
5. Configure:
   - **Name**: bfhl-api
   - **Environment**: Python3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn bajaj:app`
6. Add environment variables:
   - `OFFICIAL_EMAIL`
   - `GEMINI_API_KEY`
7. Click "Create Web Service"
8. Copy the public URL

### Option 4: Local Testing with ngrok

```bash
# Install ngrok (if not installed)
pip install pyngrok

# Run Flask app
python bajaj.py

# In another terminal, run ngrok
ngrok http 5000

# Use the generated URL for testing
# Note: URL expires when ngrok stops
```

---

## 📂 Project Structure

```
Bajaj/
├── bajaj.py              # Main Flask application
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (keep secret!)
├── .env.example          # Template for .env
├── .gitignore           # Git ignore rules
├── Procfile             # Deployment configuration
├── runtime.txt          # Python version specification
└── README.md            # This file
```

---

## 🔧 Configuration

Edit `.env` file to configure:

```env
# Your Chitkara University email
OFFICIAL_EMAIL=your_email@chitkara.edu.in

# Google Gemini API Key
GEMINI_API_KEY=your_api_key_here

# Server configuration
PORT=5000
DEBUG=False  # Set to True for development only
```

---

## 🐛 Error Codes & Handling

| Status | Error | Cause |
|--------|-------|-------|
| 200 | Success | Valid request processed |
| 400 | Bad Request | Invalid input, missing fields, type mismatch |
| 404 | Not Found | Endpoint doesn't exist |
| 405 | Method Not Allowed | Wrong HTTP method (e.g., GET instead of POST) |
| 500 | Internal Error | Server error (logged for debugging) |

---

## 📝 Notes

- All responses include `is_success` and `official_email` fields
- Error responses include `is_success: false` and error message
- Multiple operations in one request will be rejected
- Missing required fields will return appropriate validation error
- Empty arrays in prime request return empty array (valid)
- LCM and HCF require non-empty arrays with positive integers
- AI responses depend on Gemini API availability
- All computation results are deterministic and consistent

---

## 🎯 Evaluation Criteria

This implementation covers:

✅ **API Response Structure** - Consistent format with `is_success`, `official_email`, `data`  
✅ **HTTP Status Codes** - Appropriate codes (200, 400, 404, 405, 500)  
✅ **Input Validation** - Strict validation for all inputs  
✅ **Error Handling** - Graceful handling, no crashes  
✅ **Security** - CORS, environment variables, no exposed secrets  
✅ **Public Accessibility** - Ready for deployment on public platforms  

---

## 📞 Support

For issues or questions:
1. Check `.env` configuration
2. Verify Gemini API key is valid
3. Check logs in console
4. Ensure all dependencies installed: `pip install -r requirements.txt`
5. Verify Python version: `python --version` (should be 3.8+)

---

## 📄 License

Chitkara University - Qualifier 1 Challenge
