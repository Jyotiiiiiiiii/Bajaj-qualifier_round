@echo off
REM Test script for BFHL API (Windows)
REM Run the Flask app first: python bajaj.py

set BASE_URL=http://localhost:5000

echo ==========================================
echo BFHL API Test Suite
echo ==========================================
echo.

echo 1. Testing GET /health
curl -X GET "%BASE_URL%/health" -H "Content-Type: application/json"
echo.
echo.

echo 2. Testing POST /bfhl - Fibonacci (7 terms)
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"fibonacci\": 7}"
echo.
echo.

echo 3. Testing POST /bfhl - Prime Numbers
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"prime\": [2, 4, 7, 9, 11, 13, 15, 17]}"
echo.
echo.

echo 4. Testing POST /bfhl - LCM
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"lcm\": [12, 18, 24]}"
echo.
echo.

echo 5. Testing POST /bfhl - HCF
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"hcf\": [24, 36, 60]}"
echo.
echo.

echo 6. Testing POST /bfhl - AI Query
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"AI\": \"What is the capital of India?\"}"
echo.
echo.

echo 7. Testing Invalid Request (Multiple Keys)
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"fibonacci\": 5, \"prime\": [2, 3, 4]}"
echo.
echo.

echo 8. Testing Invalid Request (No Valid Keys)
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"invalid\": \"data\"}"
echo.
echo.

echo 9. Testing Invalid Fibonacci (non-integer)
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"fibonacci\": \"seven\"}"
echo.
echo.

echo 10. Testing Invalid Fibonacci (negative)
curl -X POST "%BASE_URL%/bfhl" -H "Content-Type: application/json" -d "{\"fibonacci\": -5}"
echo.
echo.

echo ==========================================
echo Tests Completed!
echo ==========================================
