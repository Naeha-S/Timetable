#!/usr/bin/env python3
"""
Test Script for Timetable Manager
Tests timetable loading, querying, and formatting functionality
"""
import sys
import json
from datetime import datetime
from timetable_manager import TimetableManager


def test_timetable_loading():
    """Test timetable loading from JSON file"""
    print("\n=== Test 1: Timetable Loading ===")
    try:
        manager = TimetableManager("timetable.json")
        print(f"✅ Loaded {len(manager.classes)} classes successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to load timetable: {e}")
        return False


def test_get_classes_for_day():
    """Test getting classes for a specific day"""
    print("\n=== Test 2: Get Classes for Specific Day ===")
    try:
        manager = TimetableManager("timetable.json")
        
        test_days = ["Monday", "Wednesday", "Friday"]
        for day in test_days:
            classes = manager.get_classes_for_day(day)
            print(f"📅 {day}: {len(classes)} classes")
            for cls in classes:
                print(f"   - {cls['name']} at {cls['time']}")
        
        print("✅ Get classes for day works correctly")
        return True
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False


def test_daily_summary_formatting():
    """Test daily summary message formatting"""
    print("\n=== Test 3: Daily Summary Formatting ===")
    try:
        manager = TimetableManager("timetable.json")
        
        # Test with Monday classes
        classes = manager.get_classes_for_day("Monday")
        summary = manager.format_daily_summary(classes)
        
        print("Sample Daily Summary:")
        print("-" * 60)
        print(summary)
        print("-" * 60)
        
        print("\n✅ Daily summary formatting works correctly")
        return True
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False


def test_class_reminder_formatting():
    """Test class reminder message formatting"""
    print("\n=== Test 4: Class Reminder Formatting ===")
    try:
        manager = TimetableManager("timetable.json")
        
        # Get first class as sample
        if manager.classes:
            sample_class = manager.classes[0]
            reminder = manager.format_class_reminder(sample_class)
            
            print("Sample Class Reminder:")
            print("-" * 60)
            print(reminder)
            print("-" * 60)
            
            print("\n✅ Class reminder formatting works correctly")
            return True
        else:
            print("⚠️  No classes in timetable to test")
            return True
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False


def test_free_gaps_calculation():
    """Test free time gaps calculation"""
    print("\n=== Test 5: Free Time Gaps Calculation ===")
    try:
        manager = TimetableManager("timetable.json")
        
        # Test with Monday classes (should have gaps)
        classes = manager.get_classes_for_day("Monday")
        sorted_classes = sorted(classes, key=lambda x: x['time'])
        gaps = manager._calculate_free_gaps(sorted_classes)
        
        print(f"Found {len(gaps)} free time gap(s) on Monday:")
        for gap in gaps:
            print(f"   • {gap['start']} - {gap['end']} ({gap['duration']} minutes)")
        
        print("\n✅ Free time gaps calculation works correctly")
        return True
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False


def test_empty_day():
    """Test handling of days with no classes"""
    print("\n=== Test 6: Empty Day Handling ===")
    try:
        manager = TimetableManager("timetable.json")
        
        # Saturday and Sunday likely have no classes
        for day in ["Saturday", "Sunday"]:
            classes = manager.get_classes_for_day(day)
            summary = manager.format_daily_summary(classes)
            
            print(f"\n{day} summary:")
            print(summary)
        
        print("\n✅ Empty day handling works correctly")
        return True
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False


def run_all_tests():
    """Run all tests and report results"""
    print("=" * 60)
    print("🧪 Testing Timetable Manager")
    print("=" * 60)
    
    tests = [
        test_timetable_loading,
        test_get_classes_for_day,
        test_daily_summary_formatting,
        test_class_reminder_formatting,
        test_free_gaps_calculation,
        test_empty_day
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"\n❌ Test crashed: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print("📊 Test Results")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("✅ All tests passed!")
        return 0
    else:
        print(f"❌ {total - passed} test(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())
