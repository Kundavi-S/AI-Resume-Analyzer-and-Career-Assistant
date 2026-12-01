from rag.text_splitter import split_text
from rag.retriever import ResumeRetriever


def test_text_splitter():
    text = "Python " * 300

    chunks = split_text(text)

    assert len(chunks) > 1


def test_retriever():
    chunks = [
        "Python programming and software development",
        "Machine learning and artificial intelligence",
        "HTML CSS and frontend development"
    ]

    retriever = ResumeRetriever(chunks)

    results = retriever.retrieve("Python programming")

    assert len(results) > 0
    assert "Python" in results[0]