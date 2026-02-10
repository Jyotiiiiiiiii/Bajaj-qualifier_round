# Technical Specifications - BFHL API

## Project Overview

**Project Name:** BFHL REST API  
**Challenge:** Chitkara University Qualifier 1  
**Challenge Date:** 10 Feb 2026  
**Target Audience:** Class of 2027  
**Duration:** 120 minutes  
**Tech Stack:** Python 3.8+ | Flask | Google Gemini API

---

## API Specifications

### Base URL
```
Development: http://localhost:5000
Production: https://your-deployed-url.com
```

### Authentication
- No authentication required
- Public API endpoints
- Rate limiting: None (for evaluation)

### Request Format
- **Content-Type:** `application/json`
- **Method:** POST for /bfhl, GET for /health
- **Encoding:** UTF-8

### Response Format
All responses are JSON with:
```json
{
  "is_success": boolean,
  "official_email": "string",
  "data": "any" OR
  "error": "string"
}
```

---

## Detailed Endpoint Specifications

### 1. GET /health

**Purpose:** Health check endpoint  
**Status:** Mandatory  
**Rate Limit:** None

**Request:**
```
GET /health
Content-Type: application/json
```

**Successful Response (200):**
```json
{
  "is_success": true,
  "official_email": "student@chitkara.edu.in"
}
```

**Error Response (500):**
```json
{
  "is_success": false,
  "official_email": "student@chitkara.edu.in",
  "error": "Health check failed"
}
```

**HTTP Status Codes:**
- 200: Success
- 500: Internal server error

---

### 2. POST /bfhl

**Purpose:** Process mathematical and AI operations  
**Status:** Mandatory  
**Rate Limit:** None

**Request Format:**
```
POST /bfhl
Content-Type: application/json

{
  "operation_key": "value"
}
```

**Constraint:** Exactly ONE operation key per request

---

#### Operation 1: fibonacci

**Request:**
```json
{
  "fibonacci": 7
}
```

**Response (200):**
```json
{
  "is_success": true,
  "official_email": "student@chitkara.edu.in",
  "data": [0, 1, 1, 2, 3, 5, 8]
}
```

**Input Validation:**
- Must be integer ✓
- Must be non-negative (≥ 0) ✓
- Must be within reasonable bounds ✓

**Edge Cases:**
- n=0 → Returns []
- n=1 → Returns [0]
- n=2 → Returns [0, 1]
- n≠integer → 400 Bad Request
- n<0 → 400 Bad Request

**Algorithm:** Standard iterative Fibonacci generation

---

#### Operation 2: prime

**Request:**
```json
{
  "prime": [2, 4, 7, 9, 11, 13, 15, 17]
}
```

**Response (200):**
```json
{
  "is_success": true,
  "official_email": "student@chitkara.edu.in",
  "data": [2, 7, 11, 13, 17]
}
```

**Input Validation:**
- Must be array ✓
- All elements must be integers ✓
- Can contain duplicates (returns unique primes) ✓
- Empty array returns [] ✓

**Edge Cases:**
- Empty array → []
- Array with negatives → Ignored
- Array with 1 → Ignored (1 is not prime)
- Non-array input → 400 Bad Request
- Non-integer elements → 400 Bad Request

**Algorithm:** Trial division method for primality testing

**Complexity:** O(n * √m) where n=array length, m=max number

---

#### Operation 3: lcm

**Request:**
```json
{
  "lcm": [12, 18, 24]
}
```

**Response (200):**
```json
{
  "is_success": true,
  "official_email": "student@chitkara.edu.in",
  "data": 72
}
```

**Input Validation:**
- Must be array ✓
- All elements must be positive integers (> 0) ✓
- Array must not be empty ✓

**Edge Cases:**
- Empty array → 400 Bad Request
- Contains zero → 400 Bad Request
- Contains negative → 400 Bad Request
- Single element → Returns that element
- Non-array input → 400 Bad Request
- Non-integer elements → 400 Bad Request

**Algorithm:** 
```
LCM(a,b) = (a * b) / GCD(a,b)
LCM(list) = reduce(LCM, list)
```

**Complexity:** O(n * log(max))

---

#### Operation 4: hcf

**Request:**
```json
{
  "hcf": [24, 36, 60]
}
```

**Response (200):**
```json
{
  "is_success": true,
  "official_email": "student@chitkara.edu.in",
  "data": 12
}
```

**Input Validation:**
- Must be array ✓
- All elements must be positive integers (> 0) ✓
- Array must not be empty ✓

**Edge Cases:**
- Empty array → 400 Bad Request
- Contains zero → 400 Bad Request
- Contains negative → 400 Bad Request
- Single element → Returns that element
- Coprime numbers → Returns 1
- Non-array input → 400 Bad Request
- Non-integer elements → 400 Bad Request

**Algorithm:** Euclidean algorithm (GCD)

**Complexity:** O(n * log(min))

**Note:** HCF = Highest Common Factor = GCD = Greatest Common Divisor

---

#### Operation 5: AI

**Request:**
```json
{
  "AI": "What is the capital city of Maharashtra?"
}
```

**Response (200):**
```json
{
  "is_success": true,
  "official_email": "student@chitkara.edu.in",
  "data": "Mumbai"
}
```

**Input Validation:**
- Must be string ✓
- Must not be empty ✓
- Any length allowed ✓
- Special characters allowed ✓

**Edge Cases:**
- Empty string → 400 Bad Request
- Non-string input → 400 Bad Request
- API key not configured → Error response
- AI API failure → Error response
- API rate limit → Error response

**Integration:**
- Service: Google Gemini API
- Model: gemini-pro
- Format: Single-word response preferred
- Timeout: 10 seconds (default)

**Response Format:**
- Extract first word from AI response
- Return as string
- Fallback to "Error" if API fails

---

## Error Handling

### Error Response Structure
```json
{
  "is_success": false,
  "official_email": "student@chitkara.edu.in",
  "error": "Description of error"
}
```

### HTTP Status Codes

| Code | Status | When Used |
|------|--------|-----------|
| 200 | OK | Successful operation |
| 400 | Bad Request | Invalid input, type mismatch |
| 404 | Not Found | Endpoint doesn't exist |
| 405 | Method Not Allowed | Wrong HTTP method |
| 500 | Internal Error | Server error |

### Error Messages

| Error | HTTP Code | Cause |
|-------|-----------|-------|
| Invalid JSON format | 400 | Malformed JSON |
| Must contain one of... | 400 | No valid operation key |
| exactly one key | 400 | Multiple operation keys |
| must be an integer | 400 | Type validation |
| must be non-negative | 400 | Value validation |
| must be a list | 400 | Type validation |
| All elements required | 400 | Type validation |
| cannot be empty | 400 | Array validation |
| must be positive | 400 | Value validation |
| Endpoint not found | 404 | Invalid URL |
| Method not allowed | 405 | Wrong HTTP method |
| Internal server error | 500 | Unexpected error |

---

## Security Specifications

### CORS Configuration
- Origin: * (Allow all origins)
- Methods: GET, POST
- Headers: Content-Type, Accept
- Credentials: False

### Data Protection
- No data persistence
- No user tracking
- No data logging (except errors)
- API keys in environment variables only

### Input Sanitization
- Type checking on all inputs
- Boundary validation
- No SQL injection (no database)
- No code injection protection needed

### Rate Limiting
- Not implemented (for evaluation)
- Production: Recommended to add

---

## Performance Specifications

### Expected Response Times
- Health check: < 50ms
- Fibonacci (n=1000): < 100ms
- Prime filter (1000 elements): < 500ms
- LCM (5 elements): < 50ms
- HCF (5 elements): < 50ms
- AI query: 1-5 seconds (depends on API)

### Resource Usage
- Memory: < 50MB per request
- CPU: Minimal (CPU-bound operations)
- Concurrent requests: Configurable

### Scalability
- Stateless: Can be horizontally scaled
- No database connections
- No file I/O
- Read-only operations

---

## Compliance & Standards

### HTTP Standards
- ✓ RESTful API design
- ✓ Standard HTTP methods
- ✓ Standard status codes
- ✓ JSON response format

### Configuration Management
- ✓ Environment variables
- ✓ Port configuration
- ✓ Debug mode toggle
- ✓ .env file support

### Code Quality
- ✓ Modular code structure
- ✓ Error handling
- ✓ Logging support
- ✓ Comments and documentation

### Deployment Ready
- ✓ Procfile for app servers
- ✓ requirements.txt for dependencies
- ✓ runtime.txt for Python version
- ✓ .gitignore for version control
- ✓ CORS enabled for web clients

---

## Testing Requirements

### Unit Tests (Recommended)
- Fibonacci: Edge cases (0, 1, 2, large N)
- Prime: Empty array, duplicates, single element
- LCM: Small numbers, large numbers, coprimes
- HCF: Small numbers, large numbers, identical
- AI: API failure simulation

### Integration Tests
- All operations with valid input
- Error handling for invalid input
- Response format validation
- Status code verification

### Edge Cases to Cover
- Boundary values
- Empty inputs
- Type mismatches
- Overflow conditions
- API failures

---

## Deployment Requirements

### Environment Variables
```env
OFFICIAL_EMAIL=student@chitkara.edu.in
GEMINI_API_KEY=your_api_key
PORT=5000
DEBUG=False
```

### Dependencies
- Python 3.8+
- Flask 3.0.0+
- Flask-CORS 4.0.0+
- google-generativeai 0.3.0+
- python-dotenv 1.0.0+

### Supported Platforms
- ✓ Vercel
- ✓ Railway
- ✓ Render
- ✓ Heroku
- ✓ Local (development)
- ✓ ngrok (testing)

---

## Database Schema

**Not Applicable** - This is a stateless, calculation-only API with no database.

---

## API Versioning

**Current Version:** 1.0

Future versions may add:
- Versioning in URL: `/v1/bfhl`
- Deprecation notices
- New operations

---

## Documentation

- ✓ README.md - Main documentation
- ✓ SETUP_GUIDE.md - Installation guide
- ✓ GITHUB_SETUP.md - Repository guide
- ✓ This file - Technical specifications
- ✓ API comments in code
- ✓ Postman collection for testing

---

## FAQ / Common Issues

**Q: API key not working?**  
A: Verify it's correct at https://aistudio.google.com

**Q: Port already in use?**  
A: Change PORT in .env or kill existing process

**Q: CORS error?**  
A: CORS is enabled, check request origin

**Q: AI operation slow?**  
A: Google Gemini API response varies, normal behavior

**Q: How to test locally?**  
A: Run `python test_api.py` or use Postman

---

## Evaluation Criteria Met

✅ **API Response Structure**  
- Consistent format with is_success and official_email fields
- Proper data structure for each operation
- Error messages for validation failures

✅ **HTTP Status Codes**  
- 200 for success
- 400 for bad request/validation
- 404 for not found
- 405 for method not allowed
- 500 for server error

✅ **Input Validation**  
- Type checking
- Boundary checking
- Format validation
- Empty check

✅ **Error Handling**  
- No crashes
- Graceful degradation
- Error reporting
- Logging support

✅ **Security**  
- CORS enabled
- Environment variables for secrets
- No exposed sensitive data
- Input sanitization

✅ **Public Accessibility**  
- Deployable to public platforms
- No authentication required
- CORS enabled for web clients
- Proper headers

---

## Version Control

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 10 Feb 2026 | Initial release |

---

**Last Updated:** 10 Feb 2026  
**Status:** Complete and Production Ready
