# 📚 Advance Learning App - PDF & Video AI Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-1.50-red?style=for-the-badge&logo=streamlit)
![LangChain](https://img.shields.io/badge/LangChain-1.0-orange?style=for-the-badge)
![Google Generative AI](https://img.shields.io/badge/Google%20Generative%20AI-Gemini-yellow?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

**🤖 AI-Powered Multi-Language Learning Platform**  
Transform PDFs and Videos into interactive learning experiences with intelligent Q&A and automatic note generation.

[Features](#-key-features) • [Setup](#-installation--setup) • [Usage](#-api-docs--usage) • [Contributing](#-contributing)

</div>

---

## ✨ Overview

**Advance Learning App** is a cutting-edge AI/ML-powered full-stack web application designed to revolutionize how students and professionals learn from digital content. Upload any PDF or video, and let the intelligent system analyze, explain, and generate comprehensive notes—all in multiple languages.

### 🎯 Perfect For:
- 📖 **Students** - Transform lectures into study materials instantly
- 👨‍🏫 **Educators** - Create supplementary learning resources
- 💼 **Professionals** - Extract key insights from technical documentation
- 🌍 **Global Learners** - Access content in your preferred language

### 💡 Why Choose This?
✅ **AI-Driven Analysis** - Powered by Google's Gemini AI and LangChain  
✅ **Multi-Modal Support** - Process both PDFs and videos seamlessly  
✅ **Intelligent Q&A** - Ask natural language questions and get precise answers  
✅ **Auto Note Generation** - Generate structured notes with diagrams and examples  
✅ **Multi-Language Support** - Answer questions in Hindi, English, Hinglish & more  
✅ **User-Friendly Interface** - Built with Streamlit for intuitive interaction  

---

## 🚀 Key Features

### 📄 PDF Upload & AI Understanding
- **Smart PDF Processing**: Upload PDFs and instantly index content with semantic embeddings
- **RAG Architecture**: Uses Retrieval-Augmented Generation for accurate context-aware answers
- **Vector Database**: Chroma DB for persistent, scalable document storage
- **Batch Processing**: Efficiently handles large PDFs with intelligent chunking

### 🎬 Video Upload & AI Understanding
- **Audio Transcription**: Automatically extracts and transcribes video audio using OpenAI Whisper
- **Keyframe Extraction**: Intelligently identifies key visual moments using OpenCV
- **Multimodal Analysis**: Combines visual and audio information for comprehensive understanding
- **Structured Insights**: Processes multiple images and transcripts simultaneously

### 🗣️ Multi-Language Question Answering
- **Language Flexibility**: Ask questions and receive answers in English or Hinglish
- **Contextual Responses**: Maintains conversation history for coherent discussions
- **Dual Explanations**: Provides both English and Hinglish explanations with examples
- **ASCII Art Support**: Includes ASCII diagrams and visual representations for better understanding

### 📝 Auto Notes Generation
- **Intelligent Summarization**: Automatically generates structured, comprehensive notes
- **Format Support**: Includes key points, diagrams, formulas, and real-world examples
- **Hinglish Explanations**: Deep explanations in accessible Hinglish language
- **Downloadable Format**: Export notes as text files for offline access

### 🌐 Web Interface
- **Intuitive Dashboard**: Beautiful, responsive Streamlit interface
- **Dual-Mode Operation**: Seamlessly switch between PDF and Video modes
- **Chat History**: Persistent conversation tracking throughout sessions
- **Real-Time Processing**: Instant feedback and responses
- **Download Options**: Export notes and maintain local copies

### ⚡ Advanced Features
- **Persistent Storage**: Chroma vector database for maintaining embeddings across sessions
- **HuggingFace Embeddings**: State-of-the-art sentence transformers for semantic understanding
- **Session Management**: Streamlit session state for smooth multi-modal workflows
- **Error Handling**: Robust error management for large files
- **Optimized Performance**: Batch processing for efficient resource utilization

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|---------------|
| **Frontend** | Streamlit 1.50.0, Altair 5.5.0 |
| **Backend** | Python 3.9+, FastAPI/Uvicorn |
| **LLM & NLP** | Google Generative AI (Gemini 2.5), LangChain 1.0, Transformers 4.57 |
| **Embeddings** | HuggingFace Embeddings, Sentence-Transformers 5.1.1 |
| **Vector Database** | Chroma DB 1.2.1 |
| **Document Processing** | PyPDF 6.1.2, LangChain Text Splitters |
| **Audio Processing** | OpenAI Whisper 20250625, MoviePy 2.2.1 |
| **Video Processing** | OpenCV 4.12.0, ImageIO 2.37.0 |
| **API & HTTP** | OpenAI SDK 2.6.0, Requests 2.32.5, HTTPX 0.28.1 |
| **Data & ML** | NumPy 2.2.0, Pandas 2.3.3, Scikit-Learn 1.7.2, PyTorch 2.9.0 |
| **Storage & Serialization** | SQLAlchemy 2.0.44, Pydantic 2.12.3 |
| **Utilities** | Python-dotenv 1.1.1, Tenacity 9.1.2, Tqdm 4.67.1 |

---

## 📁 Project Structure

```
Advance_Learning_App_pdf_and_video/
│
├── 📄 app.py                          # Main Streamlit web application (entry point)
│                                      # Handles PDF/Video routing & session management
│
├── 📄 apps.py                         # Alternative app configuration
│                                      # Contains multi-modal chat bot interface
│
├── 📄 RAG_chatbot.py                  # PDF Question Answering System
│                                      # - load(): Initialize LLM, embeddings & Chroma DB
│                                      # - embedding_chroma_db(): Create vector store
│                                      # - similarity_search(): Retrieve relevant context
│                                      # - query_llm(): Generate context-aware answers
│
├── 📄 chat_with_video.py              # Video Processing & Notes Generation
│                                      # - extract_audio(): Extract audio from video
│                                      # - transcribe_audio_with_timestamps(): Generate transcript
│                                      # - extract_keyframes(): Identify key visual moments
│                                      # - call_gemini_multimodal(): Analyze frames & audio
│                                      # - clean_text(): Post-process AI output
│
├── 📄 video_chatbot.py                # Video Q&A System
│                                      # - load(): Initialize Gemini LLM
│                                      # - query_llm(): Answer questions about video notes
│
├── 📄 requirements.txt                # Python dependencies (179 packages)
│
├── 📓 Rag_Agent_chatbot (1).ipynb     # Jupyter notebook for PDF chatbot development
│
├── 📓 chat_with_your_video (1).ipynb  # Jupyter notebook for video processing pipeline
│
├── 📄 main.py                         # Application entry point
│
└── README.md                          # Project documentation
```

### 📋 File Descriptions

| File | Purpose | Key Functions |
|------|---------|-----------------|
| `app.py` | Main web interface | Home page routing, PDF/Video upload handling |
| `RAG_chatbot.py` | PDF RAG system | Vector DB creation, similarity search, LLM queries |
| `chat_with_video.py` | Video pipeline | Audio extraction, transcription, frame analysis |
| `video_chatbot.py` | Video QA | Question answering on video notes |
| `requirements.txt` | Dependencies | 179 Python packages for full functionality |

---

## ⚙️ Installation & Setup

### Prerequisites

- **Python 3.9 or higher** - [Download](https://www.python.org/downloads/)
- **pip** - Python package manager (included with Python)
- **Git** - [Download](https://git-scm.com/downloads)
- **Google Generative AI API Key** - [Get Free API Key](https://aistudio.google.com/apikey)
- **FFmpeg** (for video processing) - [Installation Guide](https://ffmpeg.org/download.html)

### Step-by-Step Installation

#### 1️⃣ Clone the Repository

```bash
git clone https://github.com/hackwhalla/Advance_Learning_App_pdf_and_video.git
cd Advance_Learning_App_pdf_and_video
```

#### 2️⃣ Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note**: Installation may take 5-10 minutes due to the large number of dependencies. Ensure you have a stable internet connection.

#### 4️⃣ Setup Environment Variables

Create a `.env` file in the project root:

```bash
# Create .env file
touch .env  # On macOS/Linux
# or create manually on Windows
```

Add your Google Generative AI API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

**How to get your API key:**
1. Visit [Google AI Studio](https://aistudio.google.com/apikey)
2. Click "Create API Key"
3. Copy your API key and paste it in `.env`

#### 5️⃣ Run the Application

**Using Streamlit (Recommended):**

```bash
streamlit run app.py
```

Your app will open at `http://localhost:8501`

**Alternative with apps.py:**

```bash
streamlit run apps.py
```

#### 6️⃣ Verify Installation

Check if everything is working:

```bash
# Test imports
python -c "import streamlit; import langchain; import whisper; print('✅ All dependencies installed successfully!')"
```

---

## 📖 API Docs / Usage

### 🖥️ Web Application Usage

#### **Mode 1: Chat with PDF**

1. **Home Screen**
   - Select "Chat with PDF" option
   - Upload your PDF file (supports any PDF up to 500MB)

2. **Processing**
   - System processes PDF and creates embeddings
   - Vector database is initialized

3. **Chat Interface**
   - Enter your question about the PDF content
   - Receive instant answers with context
   - View bilingual explanations (English + Hinglish)
   - Access chat history throughout the session

4. **Available Actions**
   - 💬 Send - Submit your question
   - 🗑️ Clear Chat - Reset conversation history
   - 🏠 Go Home - Return to mode selection

#### **Mode 2: Chat with Video**

1. **Home Screen**
   - Select "Chat with Video" option
   - Upload your MP4 video file

2. **Automatic Processing**
   - Extracts audio from video
   - Transcribes audio with timestamps
   - Extracts key visual frames
   - Generates comprehensive notes using Gemini AI

3. **Dual Interface**
   - **Left Panel**: View and edit auto-generated notes
   - **Right Panel**: Ask questions about the video content

4. **Export Notes**
   - Download button for offline access
   - Notes saved as text file

### 🔧 Core API Functions

#### **RAG Chatbot (PDF Mode)**

```python
from RAG_chatbot import load, similarity_search, query_llm

# 1. Load PDF and initialize system
llm, embedding, vectorstore = load("path/to/your/document.pdf")

# 2. Search similar content
relevant_texts = similarity_search(vectorstore, "Your question here")

# 3. Get LLM response
answer = query_llm(relevant_texts, "Your question here", llm)
print(answer)
```

**Function Signatures:**

```python
def load(file_path: str) -> tuple:
    """
    Initialize LLM, embeddings, and vector store for a PDF.
    
    Args:
        file_path (str): Path to PDF file
        
    Returns:
        tuple: (llm, embedding_model, vectorstore)
    """

def similarity_search(vectorstore, query: str, k: int = 3) -> list:
    """
    Retrieve top-k similar documents from vector store.
    
    Args:
        vectorstore: Chroma vector database
        query (str): User question
        k (int): Number of results to retrieve
        
    Returns:
        list: Relevant document chunks
    """

def query_llm(texts: list, query: str, llm) -> str:
    """
    Generate answer using LLM with retrieved context.
    
    Args:
        texts (list): Context documents
        query (str): User question
        llm: Language model instance
        
    Returns:
        str: Generated answer with Hinglish explanation
    """
```

#### **Video Processing (Video Mode)**

```python
import chat_with_video as cwv

# 1. Extract audio
audio_file = cwv.extract_audio("video.mp4")

# 2. Transcribe with timestamps
segments = cwv.transcribe_audio_with_timestamps(audio_file)

# 3. Extract keyframes
frames, times = cwv.extract_keyframes("video.mp4", "output_dir")

# 4. Generate notes (multimodal)
notes = cwv.call_gemini_multimodal("output_dir", transcript_text)

# 5. Clean and format
clean_notes = cwv.clean_text(notes)
```

#### **Video Q&A**

```python
import video_chatbot as vc

# 1. Load video LLM
llm = vc.load()

# 2. Query about video content
response = vc.query_llm(notes, "Your question", llm)
```

### 📊 Example Workflows

#### Example 1: PDF Question Answering

```python
from RAG_chatbot import load, similarity_search, query_llm

# Initialize
llm, embedding, vectorstore = load("lecture_notes.pdf")

# Ask questions
questions = [
    "What are the main topics covered?",
    "Explain the first concept with examples",
    "Summarize chapter 3"
]

for q in questions:
    context = similarity_search(vectorstore, q)
    answer = query_llm(context, q, llm)
    print(f"Q: {q}\nA: {answer}\n")
```

#### Example 2: Video Processing Pipeline

```python
import chat_with_video as cwv
import time

# Upload and process video
video_path = "lecture.mp4"

# Step 1: Extract audio
audio = cwv.extract_audio(video_path)
time.sleep(1)

# Step 2: Transcribe
segments = cwv.transcribe_audio_with_timestamps(audio)
transcript = cwv.single_segment_to_list(cwv.combine_segments(segments))
time.sleep(1)

# Step 3: Extract frames
frames, times = cwv.extract_keyframes(video_path, "keyframes")

# Step 4: Generate notes
notes = cwv.call_gemini_multimodal("keyframes", transcript)
clean_notes = cwv.clean_text(notes)

# Step 5: Cleanup
cwv.delete_path("keyframes", video_path, audio)

print(clean_notes)
```

---

## 🌍 Multi-Language Support

### Supported Languages

| Language | Code | Support Level |
|----------|------|----------------|
| **English** | `en` | ✅ Full Support |
| **Hindi** | `hi` | ✅ Full Support (via Hinglish) |
| **Hinglish** | `hi-en` | ✅ Full Support (Mixed English-Hindi) |

### How Multi-Language Works

The application provides **automatic bilingual responses**:

1. **Primary Response**: Answer in English with clear explanations
2. **Secondary Response**: "Hinglish Explanation" section in mixed Hindi-English
   - Uses Hindi for concepts and definitions
   - Uses English for technical terms
   - Includes real-world examples in Indian context

### Example Output

```
User Question: What is photosynthesis?

Bot Response:
Photosynthesis is the process by which plants convert light energy into 
chemical energy. It involves two main stages: light-dependent and 
light-independent reactions.

Hinglish Explanation:
Photosynthesis ek biological process hai jismein plants sunlight ko use 
karke glucose (sugar) banate hain. Green leaves mein chlorophyll hota hai 
jo light absorb karta hai. Isse plant ko energy milti hai.
```

### Extending Language Support

To add more languages, modify the system prompt in:
- **`RAG_chatbot.py`** (line 51-60)
- **`video_chatbot.py`** (line 17-26)

---

## 📸 Screenshots

### Dashboard & Interfaces

**Home Page - Mode Selection**
```
[Dashboard Screenshot Placeholder]
📚 Multi-Modal Chat Bot
├── Chat with PDF
└── Chat with Video
```

**PDF Chat Interface**
```
[PDF Chat Screenshot Placeholder]
💬 PDF Chat Bot
├── Chat History
├── User: "What are the main topics?"
├── Bot: [Detailed Answer]
└── [Clear Chat] [Go Home]
```

**Video Chat Interface**
```
[Video Chat Screenshot Placeholder]
🎥 Video Chat Bot with Notes
├── LEFT: 📝 Video Notes (Editable)
├── RIGHT: 💬 Chat with Video Content
├── [Download Notes] [Go Home]
└── [Clear Chat]
```

---

## 🤝 Contributing

We ❤️ contributions! Here's how to get started:

### Fork & Clone

```bash
# 1. Fork the repository on GitHub
# 2. Clone your fork
git clone https://github.com/YOUR_USERNAME/Advance_Learning_App_pdf_and_video.git
cd Advance_Learning_App_pdf_and_video
```

### Create Feature Branch

```bash
# Create a new branch for your feature
git checkout -b feature/your-feature-name

# Example: git checkout -b feature/add-spanish-support
```

### Make Changes & Commit

```bash
# Make your changes
# Commit with clear messages
git commit -m "feat: Add Spanish language support"

# Push to your fork
git push origin feature/your-feature-name
```

### Submit Pull Request

1. Go to GitHub and create a Pull Request
2. Fill in the PR template with:
   - ✅ What changes you made
   - 🎯 Why you made them
   - 🧪 How to test the changes
3. Link any related issues

### Development Guidelines

- ✅ Follow PEP 8 style guide
- ✅ Add docstrings to functions
- ✅ Test locally before submitting
- ✅ Update documentation for new features
- ✅ Keep commits atomic and well-described

### Issues

Found a bug? Have a suggestion?

```bash
# Report issues on GitHub with:
- Detailed description
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version)
```

---

## 📄 License

This project is licensed under the **MIT License** - see details below.

```
MIT License

Copyright (c) 2024 hackwhalla

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**License Summary**: You are free to use, modify, and distribute this software for personal and commercial purposes with proper attribution.

---

## 👨‍💻 Author

**Created by**: [hackwhalla](https://github.com/hackwhalla)

### Get in Touch

- 🐙 **GitHub**: [@hackwhalla](https://github.com/hackwhalla)
- 📧 **Email**: [Add your email]
- 💼 **LinkedIn**: [Add LinkedIn profile]
- 🌐 **Website**: [Add personal website]

### Show Your Support

If you found this project helpful:
- ⭐ **Star** this repository
- 🍴 **Fork** for your own use
- 📢 **Share** with your network
- 🐛 **Report issues** to improve it

---

## 🎓 Learning Resources

### Documentation
- [Streamlit Docs](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [Google Generative AI](https://ai.google.dev/)
- [Chroma Vector Database](https://docs.trychroma.com/)

### Related Projects
- [LLM Chatbots](https://github.com/topics/llm-chatbot)
- [RAG Systems](https://github.com/topics/rag)
- [Streamlit Apps](https://github.com/topics/streamlit)

---

## 🚀 Roadmap

### Upcoming Features
- [ ] Support for additional document formats (DOCX, PPT)
- [ ] Real-time collaborative editing
- [ ] Advanced analytics dashboard
- [ ] Cloud deployment options
- [ ] Mobile app version
- [ ] Additional language support
- [ ] Audio file direct upload
- [ ] Integration with learning platforms

---

<div align="center">

### ⭐ If you found this project helpful, please consider giving it a star!

**Made with ❤️ by the Community**

[⬆ Back to Top](#-advance-learning-app---pdf--video-ai-assistant)

</div>