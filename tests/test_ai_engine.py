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
            user_profile="CSE Student",
            primary_use_cases=["Coding", "Android Development", "AI Learning"],
            performance_level="High",
            gpu_needed=True,
            priority=["RAM", "CPU", "GPU"],
            usage_category="Programming + AI"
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
        self.assertEqual(result["user_profile"], "CSE Student")
        self.assertEqual(result["performance_level"], "High")
        self.assertTrue(result["gpu_needed"])
        self.assertEqual(result["usage_category"], "Programming + AI")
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
        self.assertEqual(result["user_profile"], "Unknown")
        self.assertEqual(result["usage_category"], "Office Work")


if __name__ == "__main__":
    unittest.main()
