import ollama

def test_ollama():
    try:
        print("Testing Ollama connection...")
        response = ollama.generate(
            model="phi3:3.8b",
            prompt="Say hello in one word",
            options={"num_predict": 10}
        )
        print(f"Response: {response['response']}")
        print("Ollama is working!")
    except Exception as e:
        print(f"Ollama error: {str(e)}")

if __name__ == "__main__":
    test_ollama()
