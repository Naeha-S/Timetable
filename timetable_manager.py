"""
Timetable Manager Module
Handles loading and querying timetable data
"""
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional


class TimetableManager:
    """Manages timetable data and queries"""
    
    def __init__(self, timetable_file: str = "timetable.json"):
        """Initialize timetable manager with data file"""
        self.timetable_file = timetable_file
        self.classes = self._load_timetable()
    
    def _load_timetable(self) -> List[Dict]:
        """Load timetable from JSON file"""
        try:
            with open(self.timetable_file, 'r') as f:
                data = json.load(f)
                return data.get('classes', [])
        except FileNotFoundError:
            print(f"Warning: {self.timetable_file} not found. Using empty timetable.")
            return []
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {self.timetable_file}. Using empty timetable.")
            return []
    
    def get_classes_for_day(self, day_name: str) -> List[Dict]:
        """Get all classes for a specific day"""
        return [cls for cls in self.classes if cls['day'] == day_name]
    
    def get_today_classes(self) -> List[Dict]:
        """Get all classes for today"""
        today = datetime.now().strftime('%A')
        return self.get_classes_for_day(today)
    
    def get_next_class(self) -> Optional[Dict]:
        """Get the next upcoming class"""
        now = datetime.now()
        today = now.strftime('%A')
        current_time = now.time()
        
        today_classes = self.get_classes_for_day(today)
        
        for cls in sorted(today_classes, key=lambda x: x['time']):
            class_time = datetime.strptime(cls['time'], '%H:%M').time()
            if class_time > current_time:
                return cls
        
        return None
    
    def format_daily_summary(self, classes: List[Dict]) -> str:
        """Format daily summary message"""
        if not classes:
            return "🎉 No classes scheduled for today! Enjoy your free day."
        
        # Sort classes by time
        sorted_classes = sorted(classes, key=lambda x: x['time'])
        
        message = "☀️ Good Morning! Here's your schedule for today:\n\n"
        
        for i, cls in enumerate(sorted_classes, 1):
            message += f"{i}. {cls['name']}\n"
            message += f"   ⏰ {cls['time']} - {cls['end_time']}\n"
            message += f"   📍 {cls['location']}\n\n"
        
        # Calculate free time gaps
        gaps = self._calculate_free_gaps(sorted_classes)
        if gaps:
            message += "⏳ Free time gaps:\n"
            for gap in gaps:
                message += f"   • {gap['start']} - {gap['end']} ({gap['duration']} minutes)\n"
        
        return message.strip()
    
    def format_class_reminder(self, cls: Dict) -> str:
        """Format class reminder message"""
        message = f"🔔 Class Reminder!\n\n"
        message += f"📚 {cls['name']}\n"
        message += f"⏰ Starts at {cls['time']}\n"
        message += f"📍 {cls['location']}\n\n"
        message += "⚡ Class starts in 10 minutes!"
        return message
    
    def _calculate_free_gaps(self, sorted_classes: List[Dict]) -> List[Dict]:
        """Calculate free time gaps between classes"""
        gaps = []
        
        for i in range(len(sorted_classes) - 1):
            current_end = datetime.strptime(sorted_classes[i]['end_time'], '%H:%M')
            next_start = datetime.strptime(sorted_classes[i + 1]['time'], '%H:%M')
            
            gap_minutes = int((next_start - current_end).total_seconds() / 60)
            
            if gap_minutes > 0:
                gaps.append({
                    'start': sorted_classes[i]['end_time'],
                    'end': sorted_classes[i + 1]['time'],
                    'duration': gap_minutes
                })
        
        return gaps
    
    def get_classes_starting_in_minutes(self, minutes: int) -> List[Dict]:
        """Get classes starting in specified minutes"""
        now = datetime.now()
        today = now.strftime('%A')
        target_time = (now + timedelta(minutes=minutes)).time()
        
        today_classes = self.get_classes_for_day(today)
        upcoming_classes = []
        
        for cls in today_classes:
            class_time = datetime.strptime(cls['time'], '%H:%M').time()
            
            # Check if class starts within the target minute window
            time_diff = datetime.combine(datetime.today(), class_time) - datetime.combine(datetime.today(), now.time())
            minutes_until_class = time_diff.total_seconds() / 60
            
            # Class should start in approximately 'minutes' time (with 1 minute tolerance)
            if minutes - 1 <= minutes_until_class <= minutes + 1:
                upcoming_classes.append(cls)
        
        return upcoming_classes
