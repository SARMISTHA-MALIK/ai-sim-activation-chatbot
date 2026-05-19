import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot import SimActivationChatbot
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Initialize chatbot
chatbot = SimActivationChatbot()

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages from users"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Get response from chatbot
        response = chatbot.process_message(user_message)
        
        return jsonify({
            'success': True,
            'response': response['message'],
            'category': response.get('category', 'general'),
            'suggestions': response.get('suggestions', [])
        }), 200
        
    except Exception as e:
        logger.error(f"Error processing message: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get available help categories"""
    categories = [
        'sim-activation',
        'ekyc-verification',
        'otp-troubleshooting',
        'number-porting',
        'signal-issues'
    ]
    return jsonify({'categories': categories}), 200

@app.route('/api/faq', methods=['GET'])
def get_faq():
    """Get FAQ based on category"""
    try:
        category = request.args.get('category', 'general')
        faq = chatbot.get_faq_by_category(category)
        return jsonify({'faq': faq}), 200
    except Exception as e:
        logger.error(f"Error fetching FAQ: {str(e)}")
        return jsonify({'error': 'Could not fetch FAQ'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=os.environ.get('FLASK_ENV') == 'development', port=port)
