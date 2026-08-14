<img width="712" height="806" alt="AI ChatBot" src="https://github.com/user-attachments/assets/16eed6bc-3187-4498-860c-3e41b3364c89" />
# AI-Powered Multilingual Customer Support Chatbot

An intelligent customer support chatbot that answers user queries using semantic search over a custom FAQ knowledge base. Supports Hindi and English. Built without any paid APIs — runs completely free.

## Live Features
- Semantic AI search — understands meaning not just keywords
- Confidence score shown under every answer
- Hindi and English language detection and response
- Graceful fallback for unknown questions
- Unanswered questions logged automatically
- Customer query log with timestamps
- Thumbs up / down feedback collection
- Typing animation delay
- Dark mode toggle
- 3 suggested question buttons on load
- 70+ FAQ questions in Hindi and English

## Tech Stack
- Python, FastAPI, FAISS, Sentence-Transformers, HuggingFace
- LangDetect for multilingual support
- HTML, CSS, JavaScript (vanilla)
- No paid APIs required

## How It Works
1. FAQ is loaded and converted into vector embeddings using sentence-transformers
2. User question is embedded and compared against all FAQ vectors using FAISS
3. Most semantically similar answer is returned with confidence score
4. Language detected automatically — Hindi questions get Hindi answers
5. Unknown questions are logged for future improvement

## Setup and Run
```bash
git clone https://github.com/Pankaj075/Ai-Support-Bot.git
cd Ai-Support-Bot
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python scripts/ingest.py
python app/main.py
```
Open http://localhost:8000

## Results
- Answers 90%+ of FAQ queries correctly
- Average response time under 500ms
- 70+ question knowledge base in Hindi and English
- Tested on real business customer support scenarios
