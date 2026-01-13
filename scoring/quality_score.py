from typing import List, Dict, Any


SEVERITY_WEIGHTS = {
    "low": 2,
    "medium": 5,
    "high": 10
}


def calculate_quality_score(issues: List[Dict[str, Any]], complexity_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Calculate an overall quality score based on issues and complexity.
    Returns a score from 0-100, where 100 is perfect code.
    """
    if not issues:
        base_score = 100
    else:
        # Calculate penalty based on issues
        total_penalty = 0
        for issue in issues:
            severity = issue.get("severity", "medium")
            weight = SEVERITY_WEIGHTS.get(severity, 5)
            total_penalty += weight

        # Cap penalty at 100 to avoid negative scores
        base_score = max(0, 100 - total_penalty)

    # Adjust score based on complexity
    complexity_penalty = _calculate_complexity_penalty(complexity_data)
    final_score = max(0, base_score - complexity_penalty)

    # Determine grade
    grade = _get_grade(final_score)

    return {
        "score": round(final_score, 1),
        "grade": grade,
        "base_score": base_score,
        "complexity_penalty": complexity_penalty,
        "total_issues": len(issues),
        "severity_breakdown": _get_severity_breakdown(issues)
    }


def _calculate_complexity_penalty(complexity_data: Dict[str, Any]) -> float:
    """
    Calculate penalty based on code complexity.
    """
    avg_complexity = complexity_data.get("average_complexity", 0)
    rating = complexity_data.get("complexity_rating", "A")

    # Penalty based on rating
    rating_penalties = {
        "A": 0,
        "B": 5,
        "C": 15,
        "D": 25,
        "E": 35
    }

    base_penalty = rating_penalties.get(rating, 0)

    # Additional penalty for very high complexity
    if avg_complexity > 20:
        base_penalty += (avg_complexity - 20) * 0.5

    return base_penalty


def _get_grade(score: float) -> str:
    """
    Convert score to letter grade.
    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def _get_severity_breakdown(issues: List[Dict[str, Any]]) -> Dict[str, int]:
    """
    Count issues by severity level.
    """
    breakdown = {"low": 0, "medium": 0, "high": 0}
    for issue in issues:
        severity = issue.get("severity", "medium")
        if severity in breakdown:
            breakdown[severity] += 1
    return breakdown
