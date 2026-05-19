# AI SIM Activation Chatbot

An intelligent chatbot application designed to provide comprehensive support for telecom services including SIM activation, eKYC verification, OTP troubleshooting, number porting, and network signal issues.

## Features

### 🔧 Core Functionalities

1. **SIM Activation Guidance**
   - Step-by-step activation process
   - Physical SIM and eSIM support
   - Troubleshooting for activation failures

2. **eKYC Verification Support**
   - Document requirements information
   - Verification process guidance
   - Status tracking assistance

3. **OTP Troubleshooting**
   - OTP delivery issues resolution
   - SMS troubleshooting
   - Resend OTP assistance

4. **Number Porting Assistance**
   - MNP (Mobile Number Portability) guidance
   - UPC (Unique Porting Code) information
   - Process timeline and requirements

5. **Signal Issue Troubleshooting**
   - Network connectivity diagnostics
   - Coverage area information
   - Connection mode optimization (2G/3G/4G/5G)

## Project Structure

```
ai-sim-activation-chatbot/
├── app.py                    # Flask application and API endpoints
├── chatbot.py               # Chatbot logic and message processing
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
├── .gitignore              # Git ignore rules
└── data/
    └── telecom_faq.json    # FAQ database
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/SARMISTHA-MALIK/ai-sim-activation-chatbot.git
cd ai-sim-activation-chatbot
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask application:
```bash
python app.py
```

2. The API will be available at `http://localhost:5000`

## API Endpoints

### POST /api/chat
Send a message to the chatbot and receive a response.

**Request:**
```json
{
  "message": "How do I activate my SIM?"
}
```

**Response:**
```json
{
  "success": true,
  "response": "To activate a new SIM card: 1) Insert the SIM 2) Contact our customer service...",
  "category": "sim-activation",
  "suggestions": ["Do you need help with physical SIM or eSIM?"]
}
```

### GET /api/health
Health check endpoint to verify the service is running.

**Response:**
```json
{
  "status": "healthy"
}
```

### GET /api/categories
Get available help categories.

**Response:**
```json
{
  "categories": [
    "sim-activation",
    "ekyc-verification",
    "otp-troubleshooting",
    "number-porting",
    "signal-issues"
  ]
}
```

### GET /api/faq?category=sim-activation
Get FAQ based on category.

**Response:**
```json
{
  "faq": [
    {
      "question": "What is the process of SIM activation?",
      "answer": "..."
    }
  ]
}
```

## Configuration

Environment Variables:
- `PORT`: Server port (default: 5000)
- `FLASK_ENV`: Environment mode (development/production)

## Technologies Used

- **Backend Framework**: Flask
- **Language**: Python 3.8+
- **CORS Support**: Flask-CORS for cross-origin requests
- **Data Format**: JSON

## Future Enhancements

- [ ] Natural Language Processing (NLP) integration
- [ ] Machine Learning model for intent classification
- [ ] Multi-language support
- [ ] Database integration for user sessions
- [ ] Real-time notification system
- [ ] Integration with telecom provider APIs
- [ ] User authentication and profile management

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.

## Support

For support, please create an issue in the repository or contact the development team.
