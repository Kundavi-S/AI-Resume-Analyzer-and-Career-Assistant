from unittest.mock import patch

from agents.resume_analysis_agent import analyze_resume


def test_resume_analysis():
    with patch(
        "agents.resume_analysis_agent.get_llm"
    ) as mock_llm:

        mock_llm.return_value.invoke.return_value.content = (
            "Resume analysis completed"
        )

        result = analyze_resume(
            "Python developer with machine learning knowledge."
        )

        assert result == "Resume analysis completed"