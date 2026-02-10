"""
Test suite for BFHL API
Run this after starting the Flask app: python bajaj.py
Usage: python test_api.py
"""

import requests
import json
from typing import Dict, Any

BASE_URL = "http://localhost:5000"

class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def print_header(text: str):
    """Print a formatted header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*50}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*50}{Colors.RESET}\n")


def print_success(text: str):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {text}{Colors.RESET}")


def print_error(text: str):
    """Print error message"""
    print(f"{Colors.RED}✗ {text}{Colors.RESET}")


def print_test(name: str, number: int):
    """Print test title"""
    print(f"\n{Colors.YELLOW}Test {number}: {name}{Colors.RESET}")
    print("-" * 50)


def print_request(data: Dict[str, Any]):
    """Print request data"""
    print(f"Request: {Colors.BOLD}{json.dumps(data, indent=2)}{Colors.RESET}")


def print_response(response: requests.Response):
    """Print response data"""
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_health():
    """Test GET /health endpoint"""
    print_test("GET /health", 1)
    
    try:
        response = requests.get(f"{BASE_URL}/health")
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("is_success") and data.get("official_email"):
                print_success("Health check passed")
                return True
            else:
                print_error("Invalid response structure")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_fibonacci():
    """Test Fibonacci operation"""
    print_test("POST /bfhl - Fibonacci", 2)
    
    request_data = {"fibonacci": 7}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("is_success") and data.get("data") == [0, 1, 1, 2, 3, 5, 8]:
                print_success("Fibonacci calculation correct")
                return True
            else:
                print_error("Invalid fibonacci result")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_prime():
    """Test Prime filter operation"""
    print_test("POST /bfhl - Prime Numbers", 3)
    
    request_data = {"prime": [2, 4, 7, 9, 11, 13, 15, 17]}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            expected = [2, 7, 11, 13, 17]
            if data.get("is_success") and data.get("data") == expected:
                print_success("Prime filter correct")
                return True
            else:
                print_error("Invalid prime filter result")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_lcm():
    """Test LCM operation"""
    print_test("POST /bfhl - LCM", 4)
    
    request_data = {"lcm": [12, 18, 24]}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("is_success") and data.get("data") == 72:
                print_success("LCM calculation correct")
                return True
            else:
                print_error("Invalid LCM result")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_hcf():
    """Test HCF operation"""
    print_test("POST /bfhl - HCF", 5)
    
    request_data = {"hcf": [24, 36, 60]}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("is_success") and data.get("data") == 12:
                print_success("HCF calculation correct")
                return True
            else:
                print_error("Invalid HCF result")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_ai():
    """Test AI operation"""
    print_test("POST /bfhl - AI Query", 6)
    
    request_data = {"AI": "What is the capital of India?"}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("is_success") and data.get("data"):
                print_success("AI query processed")
                return True
            else:
                print_error("Invalid AI response")
                return False
        else:
            print_error(f"Expected 200, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_invalid_multiple_keys():
    """Test invalid request with multiple keys"""
    print_test("Invalid Request - Multiple Keys", 7)
    
    request_data = {"fibonacci": 5, "prime": [2, 3, 4]}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 400 and not response.json().get("is_success"):
            print_success("Correctly rejected multiple keys")
            return True
        else:
            print_error("Should return 400 for multiple keys")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_invalid_no_keys():
    """Test invalid request with no valid keys"""
    print_test("Invalid Request - No Valid Keys", 8)
    
    request_data = {"invalid": "data"}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 400 and not response.json().get("is_success"):
            print_success("Correctly rejected invalid keys")
            return True
        else:
            print_error("Should return 400 for no valid keys")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_invalid_fibonacci_type():
    """Test invalid fibonacci with non-integer"""
    print_test("Invalid Input - Fibonacci Non-Integer", 9)
    
    request_data = {"fibonacci": "seven"}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 400 and not response.json().get("is_success"):
            print_success("Correctly rejected non-integer fibonacci")
            return True
        else:
            print_error("Should return 400 for non-integer fibonacci")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_invalid_fibonacci_negative():
    """Test invalid fibonacci with negative number"""
    print_test("Invalid Input - Fibonacci Negative", 10)
    
    request_data = {"fibonacci": -5}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 400 and not response.json().get("is_success"):
            print_success("Correctly rejected negative fibonacci")
            return True
        else:
            print_error("Should return 400 for negative fibonacci")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_invalid_lcm_empty():
    """Test invalid LCM with empty array"""
    print_test("Invalid Input - LCM Empty Array", 11)
    
    request_data = {"lcm": []}
    print_request(request_data)
    
    try:
        response = requests.post(f"{BASE_URL}/bfhl", json=request_data)
        print_response(response)
        
        if response.status_code == 400 and not response.json().get("is_success"):
            print_success("Correctly rejected empty LCM array")
            return True
        else:
            print_error("Should return 400 for empty LCM array")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def test_404_not_found():
    """Test 404 error"""
    print_test("404 - Endpoint Not Found", 12)
    
    try:
        response = requests.get(f"{BASE_URL}/invalid-endpoint")
        
        if response.status_code == 404:
            print_success("Correctly returned 404")
            return True
        else:
            print_error(f"Expected 404, got {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Exception: {str(e)}")
        return False


def run_all_tests():
    """Run all tests and report results"""
    print_header("BFHL API Test Suite")
    
    tests = [
        test_health,
        test_fibonacci,
        test_prime,
        test_lcm,
        test_hcf,
        test_ai,
        test_invalid_multiple_keys,
        test_invalid_no_keys,
        test_invalid_fibonacci_type,
        test_invalid_fibonacci_negative,
        test_invalid_lcm_empty,
        test_404_not_found,
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print_error(f"Test failed with exception: {str(e)}")
            results.append(False)
    
    # Print summary
    print_header("Test Summary")
    passed = sum(results)
    total = len(results)
    
    print(f"Tests Passed: {Colors.GREEN}{passed}/{total}{Colors.RESET}")
    
    if passed == total:
        print(f"\n{Colors.GREEN}{Colors.BOLD}All tests passed! ✓{Colors.RESET}\n")
    else:
        failed = total - passed
        print(f"\n{Colors.RED}{Colors.BOLD}{failed} test(s) failed ✗{Colors.RESET}\n")


if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Tests interrupted by user{Colors.RESET}\n")
    except requests.exceptions.ConnectionError:
        print(f"\n{Colors.RED}{Colors.BOLD}ERROR: Cannot connect to {BASE_URL}{Colors.RESET}")
        print(f"{Colors.YELLOW}Make sure the Flask app is running: python bajaj.py{Colors.RESET}\n")
