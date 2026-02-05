"""
Scheduler Module
Handles scheduling of daily summaries and class reminders
"""
import schedule
import time
import pytz
from datetime import datetime
from timetable_manager import TimetableManager
from notification_service import NotificationService


class ReminderScheduler:
    """Schedules and manages automated reminders"""
    
    def __init__(self, timetable_manager: TimetableManager, notification_service: NotificationService):
        """Initialize scheduler with timetable manager and notification service"""
        self.timetable_manager = timetable_manager
        self.notification_service = notification_service
        self.ist_tz = pytz.timezone('Asia/Kolkata')
    
    def send_daily_summary(self):
        """Send daily morning summary"""
        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Sending daily summary...")
        
        classes = self.timetable_manager.get_today_classes()
        summary = self.timetable_manager.format_daily_summary(classes)
        
        success = self.notification_service.send_daily_summary(summary)
        
        if success:
            print("Daily summary sent successfully!")
        else:
            print("Failed to send daily summary.")
    
    def check_and_send_reminders(self):
        """Check for classes starting in 10 minutes and send reminders"""
        classes = self.timetable_manager.get_classes_starting_in_minutes(10)
        
        for cls in classes:
            print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Sending reminder for {cls['name']}...")
            reminder = self.timetable_manager.format_class_reminder(cls)
            
            success = self.notification_service.send_class_reminder(reminder)
            
            if success:
                print(f"Reminder sent for {cls['name']}!")
            else:
                print(f"Failed to send reminder for {cls['name']}.")
    
    def setup_schedules(self):
        """Setup all scheduled jobs"""
        # Daily morning summary at 07:00 AM IST
        schedule.every().day.at("07:00").do(self.send_daily_summary)
        
        # Check for class reminders every minute
        schedule.every().minute.do(self.check_and_send_reminders)
        
        print("✅ Schedules configured:")
        print("   - Daily summary: 07:00 AM IST")
        print("   - Class reminders: 10 minutes before each class")
        print("\nScheduler is running... Press Ctrl+C to stop.")
    
    def run(self):
        """Start the scheduler loop"""
        self.setup_schedules()
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n👋 Scheduler stopped by user.")
