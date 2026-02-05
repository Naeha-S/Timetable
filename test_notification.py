#!/usr/bin/env python3
"""
Manual Test Script for Notification Service
Tests Twilio SMS integration (requires valid credentials)
"""
import os
import sys
from dotenv import load_dotenv
from notification_service import NotificationService


def test_notification_service():
    """Test notification service initialization and SMS sending"""
    print("=" * 60)
    print("📱 Testing Notification Service")
    print("=" * 60)
    print()
    
    # Load environment variables
    load_dotenv()
    
    print("=== Test 1: Environment Variables Check ===")
    required_vars = ['TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN', 'TWILIO_PHONE_NUMBER', 'YOUR_PHONE_NUMBER']
    missing_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if not value:
            missing_vars.append(var)
            print(f"❌ {var}: Not set")
        else:
            # Mask sensitive information
            if 'TOKEN' in var or 'SID' in var:
                masked = value[:4] + '*' * (len(value) - 8) + value[-4:] if len(value) > 8 else '***'
                print(f"✅ {var}: {masked}")
            else:
                print(f"✅ {var}: {value}")
    
    if missing_vars:
        print(f"\n❌ Missing required variables: {', '.join(missing_vars)}")
        print("Please create a .env file with your Twilio credentials.")
        return False
    
    print("\n=== Test 2: Notification Service Initialization ===")
    try:
        notification_service = NotificationService()
        print("✅ Notification service initialized successfully")
    except Exception as e:
        print(f"❌ Failed to initialize: {e}")
        return False
    
    print("\n=== Test 3: Send Test SMS ===")
    print("⚠️  This will send an actual SMS to your phone number!")
    response = input("Do you want to continue? (yes/no): ").strip().lower()
    
    if response == 'yes':
        test_message = "🧪 Test message from College Timetable Reminder System!\n\nIf you received this, the system is working correctly. ✅"
        
        try:
            success = notification_service.send_sms(test_message)
            if success:
                print("\n✅ Test message sent successfully!")
                print("Check your phone for the message.")
                return True
            else:
                print("\n❌ Failed to send test message")
                return False
        except Exception as e:
            print(f"\n❌ Error sending message: {e}")
            return False
    else:
        print("\n⏭️  Skipped SMS sending test")
        print("✅ Notification service is configured correctly (not tested with actual SMS)")
        return True


if __name__ == "__main__":
    success = test_notification_service()
    sys.exit(0 if success else 1)
