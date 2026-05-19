import json
import os
from typing import Dict, List, Any
import re
import logging

logger = logging.getLogger(__name__)

class SimActivationChatbot:
    """AI Chatbot for SIM activation and telecom support"""
    
    def __init__(self):
        self.faq_data = self._load_faq_data()
        self.categories = {
            'sim-activation': self._handle_sim_activation,
            'ekyc-verification': self._handle_ekyc,
            'otp-troubleshooting': self._handle_otp,
            'number-porting': self._handle_number_porting,
            'signal-issues': self._handle_signal_issues
        }
    
    def _load_faq_data(self) -> Dict:
        """Load FAQ data from JSON file"""
        try:
            faq_path = os.path.join('data', 'telecom_faq.json')
            if os.path.exists(faq_path):
                with open(faq_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error loading FAQ data: {str(e)}")
        return {}
    
    def process_message(self, user_message: str) -> Dict[str, Any]:
        """Process user message and return appropriate response"""
        user_message_lower = user_message.lower().strip()
        
        # Detect category from user message
        category = self._detect_category(user_message_lower)
        
        # Route to appropriate handler
        if category in self.categories:
            handler = self.categories[category]
            response = handler(user_message_lower)
        else:
            response = self._handle_general_inquiry(user_message_lower)
        
        return response
    
    def _detect_category(self, message: str) -> str:
        """Detect the category of user query"""
        keywords = {
            'sim-activation': ['activate', 'sim', 'new sim', 'sim card', 'activation', 'install'],
            'ekyc-verification': ['ekyc', 'verification', 'kyc', 'identity', 'verify'],
            'otp-troubleshooting': ['otp', 'code', 'sms', 'not received', 'didn\'t get'],
            'number-porting': ['porting', 'mnp', 'change number', 'switch', 'port number'],
            'signal-issues': ['signal', 'network', 'no service', 'poor signal', 'connectivity']
        }
        
        for category, keywords_list in keywords.items():
            for keyword in keywords_list:
                if keyword in message:
                    return category
        
        return 'general'
    
    def _handle_sim_activation(self, message: str) -> Dict[str, Any]:
        """Handle SIM activation queries"""
        response = {
            'message': self._get_faq_answer('sim-activation', 'What is the process of SIM activation?'),
            'category': 'sim-activation',
            'suggestions': [
                'Do you need help with physical SIM or eSIM?',
                'Would you like to know the activation steps?',
                'Do you have any issue with your existing SIM?'
            ]
        }
        return response
    
    def _handle_ekyc(self, message: str) -> Dict[str, Any]:
        """Handle eKYC verification queries"""
        response = {
            'message': self._get_faq_answer('ekyc-verification', 'What is eKYC verification?'),
            'category': 'ekyc-verification',
            'suggestions': [
                'Do you need to complete your eKYC verification?',
                'What documents do you have available?',
                'Are you experiencing issues with verification?'
            ]
        }
        return response
    
    def _handle_otp(self, message: str) -> Dict[str, Any]:
        """Handle OTP troubleshooting queries"""
        response = {
            'message': self._get_faq_answer('otp-troubleshooting', 'I didn\'t receive my OTP'),
            'category': 'otp-troubleshooting',
            'suggestions': [
                'Have you waited for at least 2 minutes?',
                'Is your phone in airplane mode?',
                'Would you like to request a new OTP?'
            ]
        }
        return response
    
    def _handle_number_porting(self, message: str) -> Dict[str, Any]:
        """Handle number porting queries"""
        response = {
            'message': self._get_faq_answer('number-porting', 'What is the mobile number portability process?'),
            'category': 'number-porting',
            'suggestions': [
                'Do you want to port your existing number?',
                'What is your current network provider?',
                'Do you have your UPC (Unique Porting Code)?'
            ]
        }
        return response
    
    def _handle_signal_issues(self, message: str) -> Dict[str, Any]:
        """Handle signal and network issues queries"""
        response = {
            'message': self._get_faq_answer('signal-issues', 'Why is my signal weak?'),
            'category': 'signal-issues',
            'suggestions': [
                'Have you tried restarting your phone?',
                'Is your phone in 2G/3G mode or 4G/5G?',
                'Would you like network troubleshooting steps?'
            ]
        }
        return response
    
    def _handle_general_inquiry(self, message: str) -> Dict[str, Any]:
        """Handle general inquiries"""
        response = {
            'message': 'Welcome to Telecom Support! I can help you with:\n' +
                      '• SIM Activation\n' +
                      '• eKYC Verification\n' +
                      '• OTP Troubleshooting\n' +
                      '• Number Porting\n' +
                      '• Signal Issues\n\n' +
                      'What would you like help with today?',
            'category': 'general',
            'suggestions': [
                'Help with SIM activation',
                'eKYC verification process',
                'OTP not received',
                'Network issues',
                'Number porting'
            ]
        }
        return response
    
    def _get_faq_answer(self, category: str, question: str) -> str:
        """Get FAQ answer from loaded data"""
        if category in self.faq_data and 'faqs' in self.faq_data[category]:
            for faq in self.faq_data[category]['faqs']:
                if question.lower() in faq.get('question', '').lower():
                    return faq.get('answer', 'I\'m not sure about that. Please try again.')
        
        # Return default answer if not found
        default_answers = {
            'sim-activation': 'To activate a new SIM card: 1) Insert the SIM 2) Contact our customer service 3) Complete verification 4) Activate online or via USSD code *101#',
            'ekyc-verification': 'eKYC is an electronic know-your-customer verification process. You\'ll need to provide your Aadhaar/PAN and take a selfie for verification.',
            'otp-troubleshooting': 'If you didn\'t receive your OTP: 1) Check your SMS inbox 2) Wait for 2-3 minutes 3) Check if you\'re in airplane mode 4) Request a new OTP',
            'number-porting': 'To port your number: 1) Get your UPC from current provider 2) Visit nearest retailer 3) Submit form with documents 4) Process takes 7-10 days',
            'signal-issues': 'To improve signal: 1) Restart your phone 2) Check network mode (2G/3G/4G/5G) 3) Move to an open area 4) Check for network outages in your area'
        }
        
        return default_answers.get(category, 'Thank you for your inquiry. How can I assist you further?')
    
    def get_faq_by_category(self, category: str) -> List[Dict]:
        """Retrieve all FAQs for a specific category"""
        if category in self.faq_data and 'faqs' in self.faq_data[category]:
            return self.faq_data[category]['faqs']
        return []
