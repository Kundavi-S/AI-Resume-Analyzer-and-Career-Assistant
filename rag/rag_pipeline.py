from rag.text_splitter import split_text
from rag.retriever import ResumeRetriever

class ResumeRAG:

    def __init__(self, resume_text):
        self.resume_text = resume_text
        self.chunks = split_text(resume_text)
        self.retriever = ResumeRetriever(self.chunks)

    def search(self, question, top_k=3):
        results = self.retriever.retrieve(question, top_k)

        if not results:
            return "No relevant resume information was retrieved."

        return "\n\n".join(results)