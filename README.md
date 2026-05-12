# 🔍 AI Google Drive Assistant

An intelligent file search assistant that lets you find Google Drive files using natural language queries powered by AI. Ask questions like "find my PDFs from last month" or "show me budget spreadsheets" and get instant results!

![AI Drive Assistant Demo]
Screenshots Link: https://drive.google.com/drive/folders/1RM-UBpeRP53RTt0eK83SaDjhe_Lk8xol?usp=sharing

## ✨ Features

- **🗣️ Natural Language Search**: Ask questions in plain English
- **📁 Smart File Detection**: Automatically recognizes file types (PDFs, images, docs, etc.)
- **📅 Date Filtering**: Find files from "last month", "this week", "today", etc.
- **💬 Conversation Memory**: Follow-up questions work naturally ("from last month" after "find PDFs")
- **🎨 Modern UI**: Beautiful interface with light/dark mode support
- **⚡ Real-time Results**: Instant search with loading indicators
- **🔗 Direct Links**: Click to open files directly in Google Drive

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Google Cloud Project with Drive API enabled
- Groq API key
- Service account credentials for Google Drive

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd tailortalk-assignment
   ```

2. **Set up Google Drive API**
   - Create a Google Cloud Project
   - Enable Google Drive API
   - Create a service account and download credentials
   - Place `service-account.json` in the `credentials/` folder

3. **Install dependencies**

   ```bash
   # Backend dependencies
   cd backend
   pip install -r requirements.txt

   # Frontend dependencies (if any)
   cd ../frontend
   pip install streamlit requests
   ```

4. **Configure environment**

   ```bash
   # In backend/.env
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Run the application**

   ```bash
   # Terminal 1: Start backend
   cd backend
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

   # Terminal 2: Start frontend
   cd frontend
   streamlit run app.py
   ```

6. **Open your browser**
   - Frontend: http://localhost:8501
   - Backend API: http://localhost:8000

## 🏗️ Architecture

```
┌─────────────────┐    HTTP     ┌─────────────────┐
│   Streamlit     │ ──────────► │    FastAPI      │
│   Frontend      │             │    Backend      │
│                 │ ◄────────── │                 │
└─────────────────┘             └─────────────────┘
                                   │
                                   ▼
                         ┌─────────────────┐
                         │   Google Drive  │
                         │      API        │
                         └─────────────────┘
```

### Components

#### Frontend (`frontend/`)

- **Streamlit App**: Modern web interface with chat-like experience
- **Real-time Updates**: Live conversation with typing indicators
- **Responsive Design**: Works on desktop and mobile
- **Theme Support**: Automatic light/dark mode adaptation

#### Backend (`backend/`)

- **FastAPI Server**: High-performance async API
- **AI Agent (`agent/`)**: Converts natural language to Google Drive queries
  - Uses Groq LLM for intelligent query generation
  - Maintains conversation context for follow-ups
- **Google Drive Integration (`services/`)**: Authenticated API calls
- **Query Validation (`validators/`)**: Ensures safe, valid queries

#### Credentials (`credentials/`)

- **Service Account**: Google Drive API authentication
- **Environment Config**: API keys and settings

### Data Flow

1. User types query in Streamlit UI
2. Frontend sends query + conversation history to FastAPI
3. AI Agent processes natural language → Google Drive query
4. Backend calls Google Drive API with generated query
5. Results returned and displayed in chat interface

## 📸 Screenshots

### Main Interface

![Main Interface](./screenshots/main-interface.png)
_Clean, modern interface with natural language input_

### Search Results

![Search Results](./screenshots/search-results.png)
_Rich results with file previews, metadata, and direct links_

### Dark Mode

![Dark Mode](./screenshots/dark-mode.png)
_Beautiful dark theme for comfortable viewing_

### Mobile View

![Mobile](./screenshots/mobile-view.png)
_Responsive design works great on all devices_

## 🔧 Configuration

### Environment Variables

Create `backend/.env`:

```env
GROQ_API_KEY=your_groq_api_key
```

### Google Drive Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable Google Drive API
4. Create a Service Account:
   - IAM & Admin → Service Accounts → Create Service Account
   - Grant "Editor" role (or Drive-specific permissions)
   - Create JSON key and download
5. Place the JSON file as `credentials/service-account.json`

### Permissions

The service account needs access to the Google Drive files you want to search. You can:

- Share specific folders with the service account email
- Add it as a viewer/editor to your drive
- Use domain-wide delegation for G Suite accounts

## 🚀 Deployment

### Local Development

```bash
# Backend
cd backend && uvicorn main:app --host 0.0.0.0 --port 8000

# Frontend
cd frontend && streamlit run app.py --server.port 8501
```

### Docker Deployment

```dockerfile
# Dockerfile for backend
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Cloud Deployment Links

- **Frontend**: [Streamlit Cloud](https://share.streamlit.io) (Deploy button in app)
- **Backend**: [Railway](https://railway.app) or [Render](https://render.com)
- **Database**: Not required (uses Google Drive API directly)

## 🤖 AI Features

### Query Understanding

The AI can understand:

- File types: "PDFs", "images", "documents", "spreadsheets"
- Date ranges: "last month", "this week", "yesterday", "recent"
- Content: "about budget", "containing marketing", "related to sales"
- Combinations: "budget PDFs from last month"

### Conversation Context

- Remembers your previous query for natural follow-ups
- "Find PDFs" → "from last month" = "PDFs from last month"
- Maintains context without storing entire conversation history

### Smart Filtering

- Prioritizes content search over filename matching
- Uses appropriate Google Drive query operators
- Validates queries for security and correctness

## 🔒 Security

- **API Key Protection**: Environment variables, never in code
- **Query Validation**: Prevents injection attacks
- **Scoped Permissions**: Service account has minimal required access
- **HTTPS**: Use HTTPS in production deployments

## 🐛 Troubleshooting

### Common Issues

**"No files found"**

- Check service account has access to your Drive files
- Try broader search terms
- Verify date ranges are reasonable

**"Invalid query generated"**

- The AI sometimes generates invalid syntax
- Try rephrasing your query
- Check the error message for details

**"Module not found"**

- Install requirements: `pip install -r requirements.txt`
- Check Python version (3.8+ required)

**Connection errors**

- Verify backend is running on port 8000
- Check firewall settings
- Ensure correct API endpoints

### Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📊 Performance

- **Response Time**: < 2 seconds for typical queries
- **Concurrent Users**: Handles multiple simultaneous searches
- **File Limit**: Returns up to 10 results per query (configurable)
- **Memory Usage**: Lightweight, suitable for cloud deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add type hints for new functions
- Update documentation for API changes
- Test with both light and dark themes

## 📄 License

This project is part of the TailorTalk assignment. See LICENSE file for details.

## 🙏 Acknowledgments

- **Google Drive API** for file access
- **Groq** for fast LLM inference
- **Streamlit** for the beautiful frontend
- **FastAPI** for the robust backend

---

**Built with ❤️ for the TailorTalk assignment**

_Find your files faster with AI-powered search!_
