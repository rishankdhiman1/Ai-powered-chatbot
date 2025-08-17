from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQMatcher:
    def __init__(self, questions: List[str]):
        self.questions = questions
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def best_match(self, user_message: str) -> Tuple[str, float]:
        if not user_message or not user_message.strip():
            return ("", 0.0)
        user_vec = self.vectorizer.transform([user_message])
        sims = cosine_similarity(user_vec, self.question_vectors).flatten()
        idx = sims.argmax()
        return (self.questions[idx], float(sims[idx]))
