#!/usr/bin/env python3
"""
Main Application Entry Point
Automated College Timetable Reminder System
"""
import os
import sys
from dotenv import load_dotenv
from timetable_manager import TimetableManager
from notification_service import NotificationService
from scheduler import ReminderScheduler


def main():
    """Main application entry point"""
    print("=" * 60)
    print("🎓 College Timetable Reminder System")
    print("=" * 60)
    print()
    
    # Load environment variables
    load_dotenv()
    
    # Verify environment variables are set
    required_vars = ['TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN', 'TWILIO_PHONE_NUMBER', 'YOUR_PHONE_NUMBER']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print("❌ Error: Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease create a .env file based on .env.example and fill in your credentials.")
        sys.exit(1)
    
    try:
        # Initialize components
        print("📚 Initializing timetable manager...")
        timetable_manager = TimetableManager("timetable.json")
        
        print("📱 Initializing notification service...")
        notification_service = NotificationService()
        
        print("⏰ Initializing scheduler...")
        scheduler = ReminderScheduler(timetable_manager, notification_service)
        
        print()
        print("=" * 60)
        
        # Start the scheduler
        scheduler.run()
        
    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
