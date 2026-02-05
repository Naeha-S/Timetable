#!/usr/bin/env python3
"""
Demo Script - Demonstrates the reminder system without sending actual SMS
Shows what messages would be generated for today's schedule
"""
from datetime import datetime
from timetable_manager import TimetableManager


def demo_system():
    """Demonstrate the reminder system functionality"""
    print("=" * 70)
    print("🎓 College Timetable Reminder System - DEMO MODE")
    print("=" * 70)
    print()
    print("This demo shows what messages the system would send,")
    print("without actually sending SMS via Twilio.")
    print()
    
    # Initialize timetable manager
    try:
        manager = TimetableManager("timetable.json")
        print(f"✅ Loaded timetable with {len(manager.classes)} classes")
    except Exception as e:
        print(f"❌ Error loading timetable: {e}")
        return
    
    print()
    print("=" * 70)
    
    # Demo 1: Daily Morning Summary
    print("\n📅 DEMO 1: Daily Morning Summary (sent at 07:00 AM IST)")
    print("-" * 70)
    
    today = datetime.now().strftime('%A')
    print(f"Today is: {today}")
    print()
    
    classes = manager.get_today_classes()
    summary = manager.format_daily_summary(classes)
    
    print("MESSAGE CONTENT:")
    print("─" * 70)
    print(summary)
    print("─" * 70)
    
    # Demo 2: Class Reminders
    print("\n\n🔔 DEMO 2: Class Reminder Alerts (sent 10 minutes before each class)")
    print("-" * 70)
    
    if classes:
        print(f"\nToday you have {len(classes)} class(es). Here's what reminders would be sent:\n")
        
        for i, cls in enumerate(sorted(classes, key=lambda x: x['time']), 1):
            print(f"Reminder #{i} - Scheduled for {cls['time']} (10 min before)")
            print("─" * 70)
            reminder = manager.format_class_reminder(cls)
            print(reminder)
            print("─" * 70)
            print()
    else:
        print("\nNo classes today - no reminders would be sent!")
    
    # Demo 3: Show schedule for all days
    print("\n\n📆 DEMO 3: Weekly Schedule Overview")
    print("-" * 70)
    
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    
    for day in days:
        day_classes = manager.get_classes_for_day(day)
        print(f"\n{day}: {len(day_classes)} class(es)")
        
        if day_classes:
            for cls in sorted(day_classes, key=lambda x: x['time']):
                print(f"  • {cls['time']}-{cls['end_time']}: {cls['name']} @ {cls['location']}")
        else:
            print("  No classes scheduled")
    
    print("\n" + "=" * 70)
    print("\n✅ Demo completed!")
    print("\nTo use the actual system:")
    print("1. Set up your Twilio credentials in .env file")
    print("2. Customize timetable.json with your schedule")
    print("3. Run: python main.py")
    print("\n" + "=" * 70)


if __name__ == "__main__":
    demo_system()
