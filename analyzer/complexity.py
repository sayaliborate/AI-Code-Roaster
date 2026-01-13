import radon.complexity as radon_complexity
from typing import Dict, Any


def calculate_complexity(code: str) -> Dict[str, Any]:
    """
    Calculate cyclomatic complexity using radon.
    Returns a dictionary with complexity scores for functions and overall average.
    """
    try:
        # Calculate complexity for each function
        complexities = radon_complexity.cc_visit(code)

        if not complexities:
            return {
                "average_complexity": 0,
                "functions": [],
                "complexity_rating": "A"
            }

        function_complexities = []
        total_complexity = 0

        for complexity in complexities:
            func_data = {
                "name": complexity.name,
                "complexity": complexity.complexity,
                "line": complexity.lineno,
                "rating": _get_complexity_rating(complexity.complexity)
            }
            function_complexities.append(func_data)
            total_complexity += complexity.complexity

        average_complexity = total_complexity / len(complexities)

        # Generate issues for high complexity functions
        issues = []
        for func in function_complexities:
            if func["complexity"] > 10:
                issues.append({
                    "type": "High Complexity",
                    "severity": "high",
                    "line": func["line"],
                    "message": f"Function '{func['name']}' has high complexity ({func['complexity']})"
                })
            elif func["complexity"] > 5:
                issues.append({
                    "type": "Medium Complexity",
                    "severity": "medium",
                    "line": func["line"],
                    "message": f"Function '{func['name']}' has medium complexity ({func['complexity']})"
                })

        return {
            "average_complexity": round(average_complexity, 2),
            "functions": function_complexities,
            "complexity_rating": _get_complexity_rating(average_complexity),
            "issues": issues
        }

    except Exception as e:
        return {
            "average_complexity": 0,
            "functions": [],
            "complexity_rating": "A",
            "issues": [{
                "type": "Complexity Analysis Error",
                "severity": "medium",
                "line": 1,
                "message": f"Could not calculate complexity: {str(e)}"
            }]
        }


def _get_complexity_rating(complexity: float) -> str:
    """
    Get a letter rating based on complexity score.
    Based on common thresholds: A (1-5), B (6-10), C (11-20), D (21-30), E (31+)
    """
    if complexity <= 5:
        return "A"
    elif complexity <= 10:
        return "B"
    elif complexity <= 20:
        return "C"
    elif complexity <= 30:
        return "D"
    else:
        return "E"
