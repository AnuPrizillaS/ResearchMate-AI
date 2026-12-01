# ResearchMate AI – AI-Powered Research and Learning Assistant

ResearchMate AI is an AI-powered research and learning assistant designed to help students and researchers understand complex topics, explore information, and interact with research content using natural language.

The project uses Google's Gemini API and FastAPI to generate intelligent responses to user queries. It is being developed with Retrieval-Augmented Generation (RAG) to support document-based question answering.

## 🚀 Features

- **AI-Powered Chatbot:** Get explanations and answers using Google's Gemini API.
- **FastAPI Backend:** Provides REST API endpoints for handling user queries.
- **Document-Based Research:** Planned PDF upload and document processing.
- **RAG Integration:** Planned retrieval-based question answering using uploaded documents.
- **Hallucination Detection:** Planned source-based answer verification.
- **Usage Analytics:** Planned token and API usage monitoring.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Google Gemini API | AI response generation |
| Google GenAI SDK | Gemini API integration |
| Streamlit | Planned frontend |
| Sentence Transformers | Planned text embeddings |
| FAISS | Planned vector search |
| PyPDF | Planned PDF processing |

## 📁 Project Structure

```text
ResearchMate-AI/
│
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── api/
│   │   └── chat.py
│   ├── services/
│   │   └── llm_service.py
│
├── frontend/
├── data/
├── tests/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AnuPrizillaS/ResearchMate-AI.git
```

### 2. Navigate to the project folder

```bash
cd ResearchMate-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
pip install google-genai
```

### 6. Configure the Gemini API key

Create a `.env` file in the root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 7. Run the FastAPI backend

```bash
python -m uvicorn backend.main:app --reload
```

### 8. Access the API documentation

Open the following URL in your browser:

http://127.0.0.1:8000/docs

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend status |
| GET | `/health` | Health check |
| POST | `/api/chat` | Send a question to the AI assistant |

## 🎯 Project Objective

The main objective of ResearchMate AI is to simplify research and learning by providing an intelligent assistant that can help users understand academic content, interact with documents, and obtain context-aware answers.

## 🚧 Development Status

The project is currently under development.

- [x] FastAPI backend setup
- [x] Gemini API integration code
- [x] Chat API endpoint
- [x] GitHub repository setup
- [ ] Stable Gemini response generation
- [ ] PDF document upload
- [ ] Text extraction and chunking
- [ ] Vector database integration
- [ ] Retrieval-Augmented Generation
- [ ] Hallucination detection
- [ ] Streamlit frontend
- [ ] Analytics and token monitoring
- [ ] Cloud deployment

## 👩‍💻 Author

**Anu Prizilla S**

GitHub: https://github.com/AnuPrizillaS

---

⭐ If you find this project interesting, consider giving the repository a star!