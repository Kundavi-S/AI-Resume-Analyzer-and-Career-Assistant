from mcp_server.mcp_tools import (
    count_resume_words,
    extract_resume_keywords,
    get_job_roles
)


def test_count_resume_words():
    assert count_resume_words("Python developer") == 2


def test_extract_resume_keywords():
    result = extract_resume_keywords(
        "I have Python and Machine Learning knowledge."
    )

    assert "python" in result
    assert "machine learning" in result


def test_get_job_roles():
    roles = get_job_roles()

    assert "Python Developer" in roles