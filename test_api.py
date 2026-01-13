import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Test the API
url = "http://localhost:8000/analyze"
data = {
    "language": "python",
    "code": """def bad_function(a, b, c, d, e, f, g):
    for i in range(10):
        for j in range(10):
            unused_var = 'never used'
            return a + b + c + d + e + f + g""",
    "model": os.getenv("OLLAMA_MODEL", "TinyLlama")  # Use environment variable for model
}

try:
    response = requests.post(url, json=data, timeout=180)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"Score: {result['score']}")
        print(f"Grade: {result['grade']}")
        print(f"Issues: {len(result['issues'])}")
        if result['issues']:
            print(f"Sample Roast: {result['issues'][0]['roast'][:100]}...")
        print("API test successful!")
    else:
        print(f"Error: {response.text}")
except Exception as e:
    print(f"Request failed: {e}")
