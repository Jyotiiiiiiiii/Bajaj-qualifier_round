'''
Chitkara University Qualifier 1 - REST API Challenge
Date: 10 Feb 2026
Author: Class of 2027

This application provides two REST APIs:
- POST /bfhl: Processes fibonacci, prime, lcm, hcf, and AI operations
- GET /health: Health check endpoint
'''

from flask import Flask, request, jsonify
from flask_cors import CORS
from functools import reduce
import math
import os
import logging
from datetime import datetime
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
OFFICIAL_EMAIL = os.getenv('OFFICIAL_EMAIL', 'your_chitkara_email@chitkara.edu.in')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')

# Configure Gemini AI
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ===================== UTILITY FUNCTIONS =====================

def is_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def generate_fibonacci(n):
    """Generate fibonacci series up to n terms"""
    if not isinstance(n, int) or n < 0:
        return []
    
    if n == 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib


def get_primes(numbers):
    """Filter prime numbers from a list"""
    if not isinstance(numbers, list):
        return []
    return [num for num in numbers if isinstance(num, int) and is_prime(num)]


def calculate_lcm(numbers):
    """Calculate LCM of a list of numbers"""
    if not numbers or not all(isinstance(n, int) and n > 0 for n in numbers):
        return None
    
    def lcm(a, b):
        return abs(a * b) // math.gcd(a, b)
    
    return reduce(lcm, numbers)


def calculate_hcf(numbers):
    """Calculate HCF (GCD) of a list of numbers"""
    if not numbers or not all(isinstance(n, int) and n > 0 for n in numbers):
        return None
    
    return reduce(math.gcd, numbers)


def get_ai_response(question):
    """Get response from Google Gemini AI"""
    try:
        if not GEMINI_API_KEY:
            return "Unable to process: API key not configured"
        
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(
            f"Answer this question with a single word if possible: {question}"
        )
        
        # Extract the first word from the response
        answer = response.text.split()[0] if response.text else "Unknown"
        return answer
    except Exception as e:
        logger.error(f"AI API Error: {str(e)}")
        return "Error"


# ===================== RESPONSE BUILDERS =====================

def success_response(data):
    """Build successful response"""
    return {
        "is_success": True,
        "official_email": OFFICIAL_EMAIL,
        "data": data
    }, 200


def error_response(message, status_code=400):
    """Build error response"""
    return {
        "is_success": False,
        "official_email": OFFICIAL_EMAIL,
        "error": message
    }, status_code


# ===================== INPUT VALIDATION =====================

def validate_post_request(data):
    """Validate POST /bfhl request"""
    if not isinstance(data, dict):
        return False, "Request body must be a JSON object"
    
    # Check that exactly one key is present
    valid_keys = ['fibonacci', 'prime', 'lcm', 'hcf', 'AI']
    present_keys = [k for k in data.keys() if k in valid_keys]
    
    if len(present_keys) == 0:
        return False, f"Request must contain one of: {', '.join(valid_keys)}"
    
    if len(present_keys) > 1:
        return False, f"Request must contain exactly one key. Found: {', '.join(present_keys)}"
    
    return True, None


# ===================== API ENDPOINTS =====================

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        return jsonify({
            "is_success": True,
            "official_email": OFFICIAL_EMAIL
        }), 200
    except Exception as e:
        logger.error(f"Health check error: {str(e)}")
        return error_response("Health check failed", 500)


@app.route('/bfhl', methods=['POST'])
def bfhl():
    """
    Main BFHL endpoint
    Handles: fibonacci, prime, lcm, hcf, AI operations
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        if data is None:
            return error_response("Invalid JSON format", 400)
        
        # Validate request
        is_valid, error_msg = validate_post_request(data)
        if not is_valid:
            return error_response(error_msg, 400)
        
        # Process fibonacci
        if 'fibonacci' in data:
            n = data.get('fibonacci')
            
            if not isinstance(n, int):
                return error_response("fibonacci must be an integer", 400)
            
            if n < 0:
                return error_response("fibonacci must be non-negative", 400)
            
            result = generate_fibonacci(n)
            return success_response(result)
        
        # Process prime
        elif 'prime' in data:
            numbers = data.get('prime')
            
            if not isinstance(numbers, list):
                return error_response("prime must be a list", 400)
            
            if not all(isinstance(num, int) for num in numbers):
                return error_response("All elements in prime array must be integers", 400)
            
            result = get_primes(numbers)
            return success_response(result)
        
        # Process LCM
        elif 'lcm' in data:
            numbers = data.get('lcm')
            
            if not isinstance(numbers, list):
                return error_response("lcm must be a list", 400)
            
            if len(numbers) == 0:
                return error_response("lcm array cannot be empty", 400)
            
            if not all(isinstance(num, int) and num > 0 for num in numbers):
                return error_response("All elements in lcm array must be positive integers", 400)
            
            result = calculate_lcm(numbers)
            return success_response(result)
        
        # Process HCF
        elif 'hcf' in data:
            numbers = data.get('hcf')
            
            if not isinstance(numbers, list):
                return error_response("hcf must be a list", 400)
            
            if len(numbers) == 0:
                return error_response("hcf array cannot be empty", 400)
            
            if not all(isinstance(num, int) and num > 0 for num in numbers):
                return error_response("All elements in hcf array must be positive integers", 400)
            
            result = calculate_hcf(numbers)
            return success_response(result)
        
        # Process AI
        elif 'AI' in data:
            question = data.get('AI')
            
            if not isinstance(question, str):
                return error_response("AI question must be a string", 400)
            
            if len(question.strip()) == 0:
                return error_response("AI question cannot be empty", 400)
            
            result = get_ai_response(question)
            return success_response(result)
    
    except Exception as e:
        logger.error(f"Unexpected error in /bfhl: {str(e)}")
        return error_response("Internal server error", 500)


# ===================== ERROR HANDLERS =====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return error_response("Endpoint not found", 404)


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors"""
    return error_response("Method not allowed", 405)


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal error: {str(error)}")
    return error_response("Internal server error", 500)


# ===================== MAIN =====================

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
