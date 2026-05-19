# AI-Powered SIM Activation Chatbot

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/downloads/)

AI-powered telecom customer support chatbot for SIM activation, eKYC verification, OTP troubleshooting, and number porting using RAG, LangChain, FastAPI, and AWS Bedrock.

## 🚀 Features

- **SIM Activation Support**: Guided assistance for activating new SIM cards
- **eKYC Verification**: Automated electronic Know Your Customer verification
- **OTP Troubleshooting**: Help with OTP delivery and verification issues
- **Number Porting**: Support for telecom number porting requests
- **RAG (Retrieval-Augmented Generation)**: Intelligent document retrieval and context-aware responses
- **Multi-turn Conversations**: Context-aware conversation management
- **AWS Bedrock Integration**: Leveraging advanced LLMs through AWS Bedrock
- **REST API**: FastAPI-based scalable backend

## 📋 Prerequisites

- Python 3.9+
- AWS Account with Bedrock access
- LangChain 0.1.0+
- FastAPI 0.104.1+

## 🔧 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/SARMISTHA-MALIK/ai-sim-activation-chatbot.git
cd ai-sim-activation-chatbot
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure AWS Credentials
```bash
aws configure
```

### 5. Set Environment Variables
```bash
cp .env.example .env
# Edit .env with your configuration
```

## 📁 Project Structure

```
ai-sim-activation-chatbot/
├── src/
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py              # Configuration management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── request_models.py  # Pydantic request models
│   │   ├── response_models.py # Pydantic response models
│   │   └── schemas.py         # Data schemas
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── document_loader.py # Document ingestion
│   │   ├── vector_store.py    # Vector database management
│   │   └── retriever.py       # RAG retriever logic
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── bedrock_client.py  # AWS Bedrock integration
│   │   ├── prompt_templates.py # LLM prompt templates
│   │   └── chain_builder.py   # LangChain chains
│   ├── chatbot/
│   │   ├── __init__.py
│   │   ├── chat_manager.py    # Chat conversation manager
│   │   ├── context_manager.py # Context handling
│   │   └── validators.py      # Input validation
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py          # API endpoints
│   │   ├── middleware.py      # Custom middleware
│   │   └── error_handlers.py  # Error handling
│   └── utils/
│       ├── __init__.py
│       ├── logger.py          # Logging configuration
│       ├── cache.py           # Caching utilities
│       └── helpers.py         # Helper functions
├── data/
│   ├── documents/             # Knowledge base documents
│   ├── samples/               # Sample data
│   └── vectors/               # Vector store (if local)
├── tests/
│   ├── __init__.py
│   ├── test_llm.py           # LLM tests
│   ├── test_rag.py           # RAG tests
│   ├── test_chatbot.py       # Chatbot tests
│   └── test_api.py           # API tests
├── notebooks/
│   ├── rag_exploration.ipynb      # RAG experimentation
│   ├── prompt_optimization.ipynb  # Prompt tuning
│   └── evaluation.ipynb           # Model evaluation
├── config/
│   ├── development.yaml       # Development config
│   ├── production.yaml        # Production config
│   └── prompts/               # Prompt templates
├── scripts/
│   ├── ingest_documents.py   # Document ingestion script
│   ├── test_bedrock.py       # Test AWS Bedrock connection
│   ├── seed_knowledge_base.py # Initialize knowledge base
│   └── benchmark.py          # Performance benchmarking
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
├── .gitignore               # Git ignore rules
├── pytest.ini               # Pytest configuration
└── README.md                # This file
```

## 🚀 Quick Start

### Run the Application

```bash
cd src
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`
API Documentation: `http://localhost:8000/docs`

### Test the Chatbot

```bash
# Run unit tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

### Docker Deployment

```bash
docker-compose up --build
```

## 📡 API Endpoints

### Chat Endpoint
```bash
POST /api/v1/chat
Content-Type: application/json

{
  "message": "I want to activate my new SIM card",
  "session_id": "user_session_123",
  "context": {
    "customer_type": "new",
    "issue_type": "sim_activation"
  }
}
```

### Health Check
```bash
GET /api/v1/health
```

### Session Management
```bash
GET /api/v1/sessions/{session_id}
DELETE /api/v1/sessions/{session_id}
```

## ⚙️ Configuration

### AWS Bedrock Setup

1. Enable Bedrock in your AWS account
2. Request access to desired models (Claude, Llama 2, etc.)
3. Set AWS credentials via `aws configure`

### Environment Variables

```env
# AWS Configuration
AWS_REGION=us-east-1
AWS_BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0

# Application
APP_ENV=development
DEBUG=True
LOG_LEVEL=INFO

# Vector Store
VECTOR_STORE_TYPE=pinecone  # or 'faiss', 'chroma'
PINECONE_API_KEY=your_key
PINECONE_INDEX_NAME=sim-chatbot

# LangChain
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_key

# API
API_PORT=8000
API_WORKERS=4
```

## 📚 Document Management

To ingest your knowledge base documents:

```bash
python scripts/ingest_documents.py \
  --input data/documents/ \
  --index-name sim-chatbot \
  --chunk-size 500 \
  --overlap 50
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_chatbot.py

# Run with markers
pytest -m unit
pytest -m integration

# Generate coverage report
pytest --cov=src --cov-report=html
```

## 📊 Performance & Monitoring

- FastAPI automatic performance metrics
- LangChain tracing integration
- CloudWatch logs for AWS Bedrock calls
- Custom prometheus metrics

## 🔐 Security

- Environment-based configuration
- AWS IAM role-based access
- API rate limiting
- Input validation and sanitization
- Secure session management

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📧 Support

For issues and questions, please open a GitHub issue or contact the maintainers.

## 🙋 Authors

- **SARMISTHA-MALIK** - *Initial work*

## 🙏 Acknowledgments

- LangChain for RAG and chain building
- AWS Bedrock for LLM access
- FastAPI for the REST framework
- The open-source community
