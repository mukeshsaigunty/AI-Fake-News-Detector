# 🔍 AI Fake News Detector

A lightweight, production-ready AI-powered fake news detection system using **LangChain**, **Gemini 2.5 Flash**, **Tavily Search API**, and **Streamlit**.

## ✨ Features

- 🤖 **AI-Powered Analysis**: Uses Gemini 2.5 Flash for intelligent fact-checking
- 🌐 **Real-Time Web Search**: Tavily Search API for up-to-date evidence
- 📊 **Structured Output**: Clean JSON responses with confidence scores
- 🎨 **Modern Dark UI**: Beautiful Streamlit interface with gradient backgrounds
- ⚡ **Lightweight**: Minimal dependencies, fast inference
- 🛡️ **No Hallucinations**: Only uses provided web evidence for analysis
- 🚀 **Production-Ready**: Proper error handling and validation

## 📋 Project Structure

```
project/
├── app.py                    # Streamlit frontend
├── fake_news_detector.py     # LangChain logic
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (template)
└── README.md                 # This file
```

## 🚀 Quick Start

### 1. Clone/Setup Project
```bash
cd news-2
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On Mac/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create/update `.env` file with your API keys:
```env
GEMINI_API_KEY=your_gemini_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

**Get API Keys:**
- **Gemini 2.5 Flash**: https://aistudio.google.com/apikey
- **Tavily Search**: https://tavily.com (sign up and get API key)

### 5. Run Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 🎯 How It Works

```
User Input (News Claim)
    ↓
Tavily Search (Top 5 Results)
    ↓
LangChain + Gemini Analysis
    ↓
JSON Output (Status + Confidence)
    ↓
Streamlit Display
```

### Verdict Logic

| Status | Condition |
|--------|-----------|
| ✅ **REAL** | Strong supporting evidence found |
| ❌ **FAKE** | Evidence contradicts the claim |
| ⚠️ **NOT ENOUGH EVIDENCE** | Insufficient or unclear evidence |

## 📝 Output Format

All responses are clean JSON:

```json
{
  "status": "REAL",
  "summary": "Chandrayaan-3 successfully completed its lunar landing on August 23, 2023.",
  "confidence": 95
}
```

## 💡 Example Claims

### ✅ REAL
- "India successfully landed Chandrayaan-3 near the Moon's south pole"
- "Elon Musk founded Tesla in 2003"

### ❌ FAKE
- "Scientists confirm humans can survive 30 days without sleep"
- "Python was released in 1995 by Bill Gates"

### ⚠️ NOT ENOUGH EVIDENCE
- "India men's team won the T20 World Cup in 2026"
- "A new planet was discovered in March 2026"

## 🛠️ Technical Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit 1.28.1 |
| LLM | Gemini 2.5 Flash |
| Search API | Tavily Search |
| Framework | LangChain 0.1.10 |
| Language | Python 3.8+ |

## ⚙️ Configuration

### Gemini Settings
- **Model**: `gemini-2.5-flash`
- **Temperature**: 0.3 (for consistent, factual responses)
- **Max Tokens**: Default (adaptive)

### Tavily Search Settings
- **Max Results**: 5 (balanced for speed and accuracy)
- **Search Depth**: Basic (faster, sufficient for fact-checking)

### System Prompt
The detector uses semantic comparison, not keyword matching:
- Compares meaning and context
- Avoids requiring exact wording matches
- Only uses provided evidence
- Prevents hallucinations

## 🔒 Environment Variables

```env
GEMINI_API_KEY=your_key_here         # Google AI API key
TAVILY_API_KEY=your_key_here         # Tavily Search API key
```

Never commit `.env` file with real keys!

## 📊 Performance

- **Avg Response Time**: 2-5 seconds
- **Token Usage**: Optimized for minimal consumption
- **Accuracy**: Depends on web evidence availability
- **Confidence Scores**: 0-100% based on evidence strength

## 🐛 Error Handling

The system gracefully handles:
- Missing API keys
- Network errors
- Invalid JSON responses
- Empty search results
- Malformed inputs

## 📚 Dependencies

```
streamlit==1.28.1              # Web UI
langchain==0.1.10              # LLM framework
langchain-google-genai==0.0.10 # Gemini integration
langchain-community==0.0.10    # Community tools (Tavily)
python-dotenv==1.0.0           # Environment variables
tavily-python==0.3.3           # Tavily Search SDK
requests==2.31.0               # HTTP requests
```

## 🎨 UI Features

- 🌙 **Dark Theme**: Eye-friendly gradient background
- 📱 **Responsive**: Works on desktop and mobile
- ⚡ **Real-time Updates**: Instant feedback on analysis
- 📊 **Confidence Visualization**: Progress bar for credibility
- 🎯 **Color-Coded Status**: Green (REAL), Red (FAKE), Yellow (UNCLEAR)
- 📋 **JSON Viewer**: Expandable raw response for developers

## ⚠️ Limitations

1. Depends on Tavily Search accuracy
2. Current events require real-time search
3. Niche topics may have limited evidence
4. Requires API keys (free tiers available)
5. English language optimized

## 💡 Best Practices

1. ✅ Verify results from multiple fact-checking sources
2. ✅ Check timestamps of web evidence
3. ✅ Review source credibility
4. ✅ Use for initial screening, not final verdict
5. ❌ Don't rely solely on this tool

## 🚀 Deployment

### Local
```bash
streamlit run app.py
```

### Streamlit Cloud
1. Push project to GitHub
2. Visit https://share.streamlit.io
3. Connect repository
4. Set environment variables in cloud settings
5. Deploy!

### Docker (Optional)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

## 📞 Support

For issues with:
- **Gemini API**: https://ai.google.dev
- **Tavily Search**: https://tavily.com
- **LangChain**: https://python.langchain.com
- **Streamlit**: https://docs.streamlit.io

## 📄 License

Open source - feel free to use and modify!

## 🎓 Learning Resources

- [LangChain Docs](https://python.langchain.com)
- [Gemini API Guide](https://ai.google.dev/docs)
- [Tavily Search API](https://tavily.com/docs)
- [Streamlit Tutorial](https://docs.streamlit.io/library/get-started)

---

**Made with ❤️ using LangChain, Gemini, and Streamlit**
