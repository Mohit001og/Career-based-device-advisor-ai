import unittest
from unittest.mock import MagicMock, patch
import os
from utils.ai_engine import analyze_user_requirements, UserRequirementsAnalysis


class TestAIEngine(unittest.TestCase):

    @patch('utils.ai_engine.genai.Client')
    @patch.dict(os.environ, {"GEMINI_API_KEY": "test_key"})
    def test_analyze_user_requirements_success(self, mock_client_class):
        # Setup mock response
        mock_client = MagicMock()
        mock_client_class.return_value = mock_client

        mock_response = MagicMock()
        mock_response.parsed = UserRequirementsAnalysis(
            recommended_specs={
                "Processor (CPU)": "Intel Core i7",
                "Memory (RAM)": "16 GB DDR5",
                "Storage": "512 GB SSD",
                "Graphics (GPU)": "NVIDIA RTX 4060",
                "Display": "15.6\" FHD",
                "Battery": "6+ hours",
                "Weight": "Under 2kg",
                "Operating System": "Windows 11"
            },
            reasoning="Suitable for developer tasks",
            future_proof_score=85,
            priority_features=["CPU", "RAM"],
            warnings=[]
        )
        mock_client.models.generate_content.return_value = mock_response

        # Execute
        result = analyze_user_requirements(
            career_role="Computer Science Student",
            budget=1500,
            usage_duration="3 years",
            tasks="Coding, Android Studio, training small neural networks"
        )

        # Verify
        self.assertEqual(result["future_proof_score"], 85)
        self.assertEqual(result["recommended_specs"]["Processor (CPU)"], "Intel Core i7")
        self.assertNotIn("error", result)

        # Verify the generate_content call
        mock_client.models.generate_content.assert_called_once()

    @patch.dict(os.environ, {}, clear=True)
    def test_analyze_user_requirements_missing_api_key(self):
        # Executing without GEMINI_API_KEY in environment
        result = analyze_user_requirements(
            career_role="Student",
            budget=800,
            usage_duration="2 years",
            tasks="taking notes, web browsing"
        )
        self.assertIn("error", result)
        self.assertEqual(result["error"], "GEMINI_API_KEY is not set.")


if __name__ == "__main__":
    unittest.main()
