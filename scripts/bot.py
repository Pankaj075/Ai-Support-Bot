from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle
from langdetect import detect

VECTOR_STORE = "vector_store/"
THRESHOLD = 1.5

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index(f"{VECTOR_STORE}index.faiss")

with open(f"{VECTOR_STORE}faq_data.pkl", "rb") as f:
    faq_data = pickle.load(f)

HINDI_RESPONSES = {
    "fallback": "मुझे खेद है, मैं इसका उत्तर नहीं दे सकता। कृपया support@company.com पर संपर्क करें।",
    "prefix": "हिंदी में उत्तर: "
}

def get_answer(user_question: str):
    try:
        lang = detect(user_question)
    except:
        lang = "en"

    embedding = model.encode([user_question])
    embedding = np.array(embedding).astype("float32")
    distances, indices = index.search(embedding, k=1)
    best_distance = distances[0][0]
    best_index = indices[0][0]

    confidence = max(0, round((1 - best_distance / 2) * 100))

    if best_distance > THRESHOLD:
        with open("unanswered_log.txt", "a", encoding="utf-8") as log:
            log.write(user_question + "\n")
        return {
            "answer": HINDI_RESPONSES["fallback"] if lang == "hi" else "I'm sorry, I don't have an answer for that. Please contact support@company.com",
            "confidence": 0,
            "lang": lang
        }

    answer = faq_data[best_index]["answer"]

    if lang == "hi":
        answer = HINDI_RESPONSES["prefix"] + answer

    return {
        "answer": answer,
        "confidence": confidence,
        "lang": lang
    }

if __name__ == "__main__":
    test_questions = [
        "How do I get my money back?",
        "मेरा पासवर्ड कैसे बदलें?",
        "What time does support open?",
        "What is the capital of France?"
    ]
    for q in test_questions:
        print(f"\nQ: {q}")
        print(f"A: {get_answer(q)}")