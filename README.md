# 🔥 CodeRoast AI

A deterministic code analyzer + LLM explainer + fun roast UI that roasts your Python code with AI-powered humor and helpful feedback.

## 🎯 Problem Statement

Code reviews can be tedious and subjective. Developers need quick, automated feedback on code quality that combines technical analysis with engaging, memorable critiques. CodeRoast AI provides:

- **Deterministic Analysis**: Static code analysis for consistent, rule-based quality scoring
- **AI-Powered Roasts**: LLM-generated humorous critiques that make code reviews fun
- **Educational Value**: Each roast includes explanations and fix suggestions
- **Local AI**: Uses Ollama models for privacy-focused, offline roast generation

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Streamlit UI  │───▶│   FastAPI       │───▶│   Ollama LLM    │
│                 │    │   Backend       │    │   (Local)       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │ Static Analyzers│
                       │ • AST Analysis  │
                       │ • Complexity    │
                       │ • Quality Score │
                       └─────────────────┘
```

### Components

- **Analyzer (`analyzer/`)**: AST-based static code analysis
  - Detects nested loops, long functions, unused variables, too many parameters
  - Cyclomatic complexity calculation using Radon

- **Scoring (`scoring/`)**: Rule-based quality scoring (0-100)
  - Severity-weighted penalties for issues
  - Complexity-based adjustments

- **LLM (`llm/`)**: Roast generation using Ollama models (e.g., Phi-3, Llama2)
  - Controlled prompts for consistent, respectful humor
  - Structured output: roast + explanation + fix

- **API (`api/`)**: FastAPI backend
  - RESTful endpoint for code analysis
  - Input validation and error handling

- **UI (`ui/`)**: Streamlit web interface
  - Code editor with syntax highlighting
  - Real-time analysis results and roasts

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.ai/) installed and running
- At least one Ollama model downloaded (recommended: `phi3:3.8b`)

### Installation

1. **Install Ollama**:
   - Download and install Ollama from [ollama.ai](https://ollama.ai/)
   - Pull a model: `ollama pull phi3:3.8b` (or any other model you prefer)

2. **Clone and setup**:
   ```bash
   git clone <repository-url>
   cd code_roaster
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Configure environment** (optional):
   ```bash
   cp .env.example .env
   # Edit .env to customize Ollama model and settings
   ```

4. **Run the API**:
   ```bash
   uvicorn api.main:app --reload
   ```

5. **Run the UI** (in separate terminal):
   ```bash
   streamlit run ui/app.py
   ```

6. **Open your browser** to `http://localhost:8501` and select your Ollama model in the sidebar

## 📊 Sample Output

### Input Code
```python
def bad_function(a, b, c, d, e, f, g):  # Too many parameters
    for i in range(10):
        for j in range(10):  # Nested loops
            unused_var = "never used"
            return a + b + c + d + e + f + g
```

### Analysis Result
```
Score: 25.0/100
Grade: F

Issues Found:
🔴 High: Nested Loop (Line 2)
🟠 Medium: Too Many Parameters (Line 1)
🟢 Low: Unused Variable (Line 4)

🤖 AI Roast: "This function has more parameters than a conspiracy theory has plot holes!"
📖 Explanation: Deep nesting and excessive parameters make code hard to read and maintain.
🔧 Fix: Break down into smaller functions with fewer parameters.
```

## 🎨 Features

- **AI-Powered Roasts**: Ollama models generate humorous, respectful critiques
- **Real-time Analysis**: Instant feedback as you type
- **Severity Breakdown**: Visual issue categorization
- **Complexity Metrics**: Cyclomatic complexity ratings
- **Export Results**: JSON API for integration
- **Responsive UI**: Works on desktop and mobile

## 🧪 Testing

Run with the provided example:
```bash
python examples/bad_code.py
```

Or paste code directly in the web UI.

## 🔧 Configuration

### API Endpoints

- `POST /analyze`: Analyze code
  ```json
  {
    "language": "python",
    "code": "def hello(): pass",
    "api_key": "your-openai-api-key"
  }
  ```

- `GET /health`: Health check
- `GET /`: API documentation

## 🎯 Interview Talking Points

### Technical Decisions
- **Deterministic Core**: Static analysis ensures consistent results vs. LLM variability
- **Local LLM**: Ollama provides privacy-focused, offline roast generation
- **Modular Architecture**: Separates analysis, scoring, and explanation for maintainability

### Scalability
- **Async Processing**: FastAPI supports concurrent requests
- **Caching**: Could add Redis for repeated analyses
- **Multi-language**: AST approach extensible to other languages

### Production Considerations
- **Error Handling**: Graceful degradation when Ollama service unavailable
- **Rate Limiting**: Prevent abuse with request throttling
- **Security**: Input sanitization and size limits

### Unique Value Proposition
- **Gamification**: Humor makes code quality engaging
- **Educational**: Each roast teaches specific improvement
- **Developer Experience**: Fast feedback loop for better habits

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new analyzers
4. Ensure Ollama integration works
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.

---

## 🐛 Troubleshooting

### Common Issues

**Ollama Connection Issues:**
- Ensure Ollama is installed and running: `ollama serve`
- Check if the model is downloaded: `ollama list`
- Pull a model if needed: `ollama pull phi3:3.8b`
- Verify Ollama API is accessible at `http://localhost:11434`

**API Server Won't Start:**
- Check if port 8000 is available
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify Python version is 3.10+

**UI Won't Load:**
- Check if port 8501 is available
- Ensure Streamlit is installed
- Try running with: `streamlit run ui/app.py --server.port 8501`

**Model Not Found Error:**
- Available models: `phi3:3.8b`, `llama2:7b`, `codellama:7b`, `mistral:7b`
- Pull the model: `ollama pull <model_name>`
- Update `.env` file with correct model name

**Slow Response Times:**
- First API call may be slow due to model loading
- Subsequent calls should be faster
- Consider using smaller models for better performance

### Getting Help

- Check the [Ollama documentation](https://github.com/jmorganca/ollama)
- Open an issue on GitHub for bugs or feature requests
- Review the API logs for detailed error messages

---

**Built with ❤️ using FastAPI, Streamlit, and Ollama. Because code reviews should be fun!**
