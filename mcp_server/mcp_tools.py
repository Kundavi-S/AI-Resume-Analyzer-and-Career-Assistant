from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AI Resume Career Assistant")


@mcp.tool()
def count_resume_words(resume_text: str) -> int:
    """Count the number of words in resume text."""
    return len(resume_text.split())


@mcp.tool()
def extract_resume_keywords(resume_text: str) -> list[str]:
    """Find common technical keywords in a resume."""

    keywords = [
        "python", "java", "machine learning",
        "deep learning", "sql", "html", "css",
        "javascript", "data analysis", "pandas",
        "numpy", "tensorflow", "pytorch",
        "langchain", "generative ai", "rag"
    ]

    text = resume_text.lower()

    return [
        keyword for keyword in keywords
        if keyword in text
    ]


@mcp.tool()
def get_job_roles() -> list[str]:
    """Return example job roles for career exploration."""

    return [
        "Python Developer",
        "Machine Learning Engineer",
        "Data Analyst",
        "Data Scientist",
        "Generative AI Developer",
        "AI Engineer"
    ]