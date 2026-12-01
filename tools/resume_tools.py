def count_resume_words(resume_text):
    return len(resume_text.split())


def extract_resume_keywords(resume_text):
    keywords = [
        "python", "java", "machine learning",
        "deep learning", "sql", "html", "css",
        "javascript", "data analysis", "pandas",
        "numpy", "tensorflow", "pytorch",
        "langchain", "generative ai", "rag"
    ]

    resume_lower = resume_text.lower()

    return [
        keyword for keyword in keywords
        if keyword in resume_lower
    ]