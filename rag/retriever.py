from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ResumeRetriever:

    def __init__(self, chunks):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        self.vectors = None

        if chunks:
            self.vectors = self.vectorizer.fit_transform(chunks)

    def retrieve(self, query, top_k=3):
        if self.vectors is None:
            return []

        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            self.vectors
        )[0]

        ranked_indices = scores.argsort()[::-1][:top_k]

        return [
            self.chunks[index]
            for index in ranked_indices
            if scores[index] > 0
        ]