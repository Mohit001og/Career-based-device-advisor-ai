import os
from typing import List, Literal, Union, Dict, Any
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from google.genai.errors import APIError
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class UserRequirementsAnalysis(BaseModel):
    """Schema representing the structured requirement analysis from Gemini."""
    user_profile: str = Field(
        ...,
        description="A concise and professional profile label of the user (e.g. 'CSE Student', 'Graphic Designer', 'Office Administrator')."
    )
    primary_use_cases: List[str] = Field(
        ...,
        description="A list of identified tasks and activities the user will run (e.g. ['Coding', 'Android Development', 'Web Browsing'])."
    )
    performance_level: Literal["Low", "Medium", "High"] = Field(
        ...,
        description="Determined performance level required (Low, Medium, or High)."
    )
    gpu_needed: bool = Field(
        ...,
        description="True if tasks like AI/ML training, gaming, 3D modeling, or video editing require a dedicated/discrete GPU. False otherwise."
    )
    priority: List[str] = Field(
        ...,
        description="An ordered list of priority components from most important to least important (e.g. ['RAM', 'CPU', 'GPU'] or ['Storage', 'Battery', 'CPU'])."
    )
    usage_category: Literal[
        "Programming",
        "Programming + AI",
        "Gaming",
        "Video Editing",
        "Graphic Design",
        "Office Work",
        "Student Use"
    ] = Field(
        ...,
        description="The classified primary usage category for the user."
    )


def analyze_user_requirements(
    career_role: str,
    budget: float,
    usage_duration: Union[int, float, str],
    tasks: str
) -> Dict[str, Any]:
    """
    Analyzes user requirement parameters using Gemini API and returns a structured profile analysis.

    Args:
        career_role: The career role or designation of the user.
        budget: Maximum budget in USD.
        usage_duration: Average duration of usage (hours/day or years).
        tasks: Specific tasks and software tools the user will run.

    Returns:
        Structured analysis dictionary conforming to UserRequirementsAnalysis schema.
    """
    # Check if API key is present
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {
            "error": "GEMINI_API_KEY is not set in environment variables.",
            "user_profile": "Unknown",
            "primary_use_cases": [],
            "performance_level": "Medium",
            "gpu_needed": False,
            "priority": [],
            "usage_category": "Office Work"
        }

    try:
        # Initialize Gemini client
        client = genai.Client(api_key=api_key)

        prompt = (
            f"Please analyze these user requirements:\n"
            f"- Career/Role: {career_role}\n"
            f"- Budget: ${budget}\n"
            f"- Usage Duration: {usage_duration}\n"
            f"- Tasks: {tasks}\n"
        )

        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=UserRequirementsAnalysis,
                system_instruction=(
                    "You are an expert AI requirement analysis engine. "
                    "Your task is to analyze user profile, budget, usage duration, and tasks. "
                    "You must classify the user into one of the designated categories and determine their requirements. "
                    "Do NOT recommend any specific laptops or hardware specifications (e.g., no Ryzen 7, i7, 16GB RAM, RTX 4050, etc.). "
                    "Only focus on requirement analysis and intent categorization."
                )
            ),
        )

        # Retrieve parsed schema object
        parsed_result = response.parsed
        if parsed_result:
            return parsed_result.model_dump()
        else:
            # Fallback to manual parsing if parsed is empty
            import json
            return json.loads(response.text)

    except APIError as api_err:
        return {
            "error": f"Gemini API error: {str(api_err)}",
            "user_profile": "Unknown",
            "primary_use_cases": [],
            "performance_level": "Medium",
            "gpu_needed": False,
            "priority": [],
            "usage_category": "Office Work"
        }
    except Exception as e:
        return {
            "error": f"Analysis failed: {str(e)}",
            "user_profile": "Unknown",
            "primary_use_cases": [],
            "performance_level": "Medium",
            "gpu_needed": False,
            "priority": [],
            "usage_category": "Office Work"
        }
