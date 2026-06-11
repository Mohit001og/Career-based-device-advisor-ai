import os
import requests
from typing import List, Literal, Union, Dict, Any
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from google.genai.errors import APIError
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class UserRequirementsAnalysis(BaseModel):
    """Schema representing the structured requirement analysis from AI."""
    recommended_specs: Dict[str, str] = Field(
        ...,
        description="Recommended specifications including Processor (CPU), Memory (RAM), Storage, Graphics (GPU), Display, Battery, Weight, and Operating System."
    )
    reasoning: str = Field(
        ...,
        description="Detailed reasoning for why these specs are appropriate based on the user's role and tasks."
    )
    future_proof_score: int = Field(
        ...,
        description="Future-proof score from 0 to 100."
    )
    priority_features: List[str] = Field(
        ...,
        description="List of top priority features to focus on."
    )
    warnings: List[str] = Field(
        ...,
        description="List of warnings or considerations given the budget."
    )


def analyze_user_requirements(
    career_role: str,
    budget: float,
    usage_duration: Union[int, float, str],
    tasks: str,
    provider: str = "gemini",
    api_key: str = "",
    base_url: str = "http://localhost:11434",
    model: str = "llama3",
    language: str = "English"
) -> Dict[str, Any]:
    """
    Analyzes user requirement parameters using Gemini API and returns a structured profile analysis.

    Args:
        career_role: The career role or designation of the user.
        budget: Maximum budget in USD.
        usage_duration: Average duration of usage (hours/day or years).
        tasks: Specific tasks and software tools the user will run.
        language: The target language for the output text fields.

    Returns:
        Structured analysis dictionary conforming to UserRequirementsAnalysis schema.
    """
    prompt = (
        f"Please analyze these user requirements:\n"
        f"- Career/Role: {career_role}\n"
        f"- Budget: {budget}\n"
        f"- Usage Duration: {usage_duration}\n"
        f"- Tasks: {tasks}\n"
        f"\n"
        f"IMPORTANT: You must write the text values of all output JSON fields (specifically the values of the keys under 'recommended_specs', the 'reasoning' explanation, any 'warnings', and 'priority_features') in this language: {language}."
    )

    if provider.lower() == "ollama":
        try:
            system_instruction = (
                "You are an expert AI requirement analysis engine. "
                "Analyze user profile, budget, usage duration, and tasks. "
                "Return a JSON object with strictly these keys: "
                "'recommended_specs' (a dictionary mapping components like 'Processor (CPU)' to specs), "
                "'reasoning' (a string), 'future_proof_score' (an integer 0-100), "
                "'priority_features' (list of strings), and 'warnings' (list of strings). "
                "Make sure to output valid JSON."
            )
            response = requests.post(
                f"{base_url.rstrip('/')}/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "system": system_instruction,
                    "format": "json",
                    "stream": False
                },
                timeout=60
            )
            response.raise_for_status()
            data = response.json()
            import json
            return json.loads(data.get("response", "{}"))
        except Exception as e:
            return {"error": f"Ollama API error: {str(e)}"}
    else:
        active_api_key = api_key if api_key else os.getenv("GEMINI_API_KEY")
        if not active_api_key:
            return {"error": "GEMINI_API_KEY is not set."}

        try:
            client = genai.Client(api_key=active_api_key)
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=UserRequirementsAnalysis,
                    system_instruction=(
                        "You are an expert AI requirement analysis engine. "
                        "Your task is to analyze user profile, budget, usage duration, and tasks. "
                        "Determine their hardware requirements and output structured JSON."
                    )
                ),
            )

            parsed_result = response.parsed
            if parsed_result:
                return parsed_result.model_dump()
            else:
                import json
                return json.loads(response.text)

        except APIError as api_err:
            return {"error": f"Gemini API error: {str(api_err)}"}
        except Exception as e:
            return {"error": f"Analysis failed: {str(e)}"}
