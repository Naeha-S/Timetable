"""
Notification Service Module
Handles sending notifications via Twilio
"""
import os
from twilio.rest import Client
from typing import Optional


class NotificationService:
    """Handles sending SMS notifications via Twilio"""
    
    def __init__(self):
        """Initialize Twilio client with credentials from environment"""
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.twilio_number = os.getenv('TWILIO_PHONE_NUMBER')
        self.user_number = os.getenv('YOUR_PHONE_NUMBER')
        
        if not all([self.account_sid, self.auth_token, self.twilio_number, self.user_number]):
            raise ValueError(
                "Missing required environment variables. Please check your .env file.\n"
                "Required: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER, YOUR_PHONE_NUMBER"
            )
        
        self.client = Client(self.account_sid, self.auth_token)
    
    def send_sms(self, message: str, to_number: Optional[str] = None) -> bool:
        """
        Send SMS message via Twilio
        
        Args:
            message: Message content to send
            to_number: Recipient phone number (defaults to user's number from env)
        
        Returns:
            True if message sent successfully, False otherwise
        """
        try:
            recipient = to_number or self.user_number
            
            message = self.client.messages.create(
                body=message,
                from_=self.twilio_number,
                to=recipient
            )
            
            print(f"✅ Message sent successfully! SID: {message.sid}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to send message: {str(e)}")
            return False
    
    def send_daily_summary(self, summary: str) -> bool:
        """Send daily morning summary"""
        return self.send_sms(summary)
    
    def send_class_reminder(self, reminder: str) -> bool:
        """Send class reminder"""
        return self.send_sms(reminder)
