from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle
import os

FAQ_FILE = "data/faq.txt"
VECTOR_STORE = "vector_store/"

def load_faq(path):
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    pairs = []
    blocks = content.strip().split("\n\n")
    for block in blocks:
        lines = block.strip().split("\n")
        if len(lines) >= 2:
            question = lines[0].replace("Q: ", "").strip()
            answer = lines[1].replace("A: ", "").strip()
            pairs.append({"question": question, "answer": answer})
    return pairs

def build_vector_store(pairs):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    questions = [p["question"] for p in pairs]
    print(f"Encoding {len(questions)} questions...")
    embeddings = model.encode(questions, show_progress_bar=True)
    embeddings = np.array(embeddings).astype("float32")
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)
    os.makedirs(VECTOR_STORE, exist_ok=True)
    faiss.write_index(index, f"{VECTOR_STORE}index.faiss")
    with open(f"{VECTOR_STORE}faq_data.pkl", "wb") as f:
        pickle.dump(pairs, f)
    print("Vector store built successfully.")

if __name__ == "__main__":
    pairs = load_faq(FAQ_FILE)
    print(f"Loaded {len(pairs)} FAQ pairs")
    build_vector_store(pairs)