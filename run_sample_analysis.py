import os
import json
from dotenv import load_dotenv
from utils.ai_engine import analyze_user_requirements

# Load environment variables
load_dotenv()

# Ensure GEMINI_API_KEY is set or ask
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("WARNING: GEMINI_API_KEY is not set. Please create a '.env' file in this directory with:")
    print("GEMINI_API_KEY=your_gemini_api_key_here\n")

# Run sample query
print("Running sample AI Requirement Analysis query...\n")
sample_result = analyze_user_requirements(
    career_role="Computer Science Student",
    budget=1500.0,
    usage_duration="3 years",
    tasks="Coding in VS Code, training basic machine learning models, running Docker containers",
    provider="gemini"
)

# Output results
print(json.dumps(sample_result, indent=4))
