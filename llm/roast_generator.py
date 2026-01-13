import ollama
from typing import Dict, Any, Optional
import os


class RoastGenerator:
    def __init__(self, model: str = "TinyLlama"):
        self.model = model  # Configurable model for Ollama

    def generate_roast(self, issue: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a roast, explanation, and fix suggestion for a code issue using Ollama.
        """
        prompt = self._build_prompt(issue)

        try:
            # Use ollama.generate for simpler API
            full_prompt = f"System: You are a senior software engineer who gives humorous but respectful feedback on code quality issues.\n\nUser: {prompt}"

            response = ollama.generate(
                model=self.model,
                prompt=full_prompt,
                options={
                    "temperature": 0.7,
                    "num_predict": 300
                }
            )

            content = response['response'].strip()

            # Parse the response (assuming it's in a structured format)
            return self._parse_response(content, issue)

        except Exception as e:
            print(f"Ollama error: {str(e)}")  # Debug logging
            return {
                "roast": "Oops, the roast generator is taking a coffee break.",
                "explanation": issue.get("message", "Unknown issue"),
                "fix": f"Error generating roast: {str(e)}. Please check your Ollama setup."
            }

    def _build_prompt(self, issue: Dict[str, Any]) -> str:
        """
        Build a prompt for the LLM based on the issue details.
        """
        issue_type = issue.get("type", "Unknown")
        message = issue.get("message", "Issue detected")
        severity = issue.get("severity", "medium")

        prompt = f"""
Given this code quality issue:
Type: {issue_type}
Severity: {severity}
Description: {message}

Please provide:
1. A short, funny roast (humorous critique, insulting)
2. A clear explanation of why this is a problem
3. A specific suggestion for how to fix it

Format your response as:
Roast: [funny comment]
Explanation: [why it's bad]
Fix: [how to improve]
"""

        return prompt.strip()

    def _parse_response(self, response: str, issue: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse the LLM response into structured format.
        """
        lines = response.split('\n')
        roast = ""
        explanation = ""
        fix = ""

        current_section = None

        for line in lines:
            line = line.strip()
            if line.lower().startswith('roast:'):
                current_section = 'roast'
                roast = line[6:].strip()
            elif line.lower().startswith('explanation:'):
                current_section = 'explanation'
                explanation = line[12:].strip()
            elif line.lower().startswith('fix:'):
                current_section = 'fix'
                fix = line[4:].strip()
            elif current_section and line:
                if current_section == 'roast':
                    roast += ' ' + line
                elif current_section == 'explanation':
                    explanation += ' ' + line
                elif current_section == 'fix':
                    fix += ' ' + line

        # Fallback if parsing fails
        if not roast:
            roast = "This code needs some tender loving care... or a complete rewrite!"
        if not explanation:
            explanation = issue.get("message", "Code quality issue detected")
        if not fix:
            fix = "Consider refactoring this code for better maintainability."

        return {
            "roast": roast.strip(),
            "explanation": explanation.strip(),
            "fix": fix.strip()
        }


# Convenience function
def generate_roast_for_issue(issue: Dict[str, Any], model: str = "TinyLlama") -> Dict[str, Any]:
    generator = RoastGenerator(model)
    return generator.generate_roast(issue)
