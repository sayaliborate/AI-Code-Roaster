from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analyzer.ast_checks import analyze_code
from analyzer.complexity import calculate_complexity
from scoring.quality_score import calculate_quality_score
from llm.roast_generator import generate_roast_for_issue

app = FastAPI(title="CodeRoast AI API", description="AI-powered code analysis and roasting", version="1.0.0")


class AnalyzeRequest(BaseModel):
    language: str = "python"
    code: str
    model: str = "TinyLlama"


class IssueResponse(BaseModel):
    type: str
    severity: str
    line: int
    message: str
    roast: str
    explanation: str
    fix: str


class AnalyzeResponse(BaseModel):
    score: float
    grade: str
    total_issues: int
    severity_breakdown: Dict[str, int]
    issues: List[IssueResponse]
    complexity: Dict[str, Any]


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_code_endpoint(request: AnalyzeRequest):
    """
    Analyze code and generate roasts for issues found.
    """
    try:
        # Validate input
        if not request.code.strip():
            raise HTTPException(status_code=400, detail="Code cannot be empty")

        if len(request.code) > 50000:  # Limit code length
            raise HTTPException(status_code=400, detail="Code is too long (max 50,000 characters)")

        if request.language.lower() != "python":
            raise HTTPException(status_code=400, detail="Only Python code analysis is supported")

        # Perform static analysis
        ast_issues = analyze_code(request.code)

        # Calculate complexity
        complexity_data = calculate_complexity(request.code)

        # Combine all issues
        all_issues = ast_issues + complexity_data.get("issues", [])

        # Calculate quality score
        score_data = calculate_quality_score(all_issues, complexity_data)

        # Generate roasts for each issue
        issues_with_roasts = []
        for issue in all_issues:
            roast_data = generate_roast_for_issue(issue, request.model)
            issue_response = IssueResponse(
                type=issue["type"],
                severity=issue["severity"],
                line=issue["line"],
                message=issue["message"],
                roast=roast_data["roast"],
                explanation=roast_data["explanation"],
                fix=roast_data["fix"]
            )
            issues_with_roasts.append(issue_response)

        # Prepare response
        response = AnalyzeResponse(
            score=score_data["score"],
            grade=score_data["grade"],
            total_issues=len(all_issues),
            severity_breakdown=score_data["severity_breakdown"],
            issues=issues_with_roasts,
            complexity={
                "average_complexity": complexity_data["average_complexity"],
                "complexity_rating": complexity_data["complexity_rating"],
                "functions": complexity_data["functions"]
            }
        )

        return response

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.get("/")
async def root():
    """
    Root endpoint with API information.
    """
    return {
        "message": "Welcome to CodeRoast AI API",
        "version": "1.0.0",
        "endpoints": {
            "POST /analyze": "Analyze Python code and get roasts"
        }
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {"status": "healthy"}
