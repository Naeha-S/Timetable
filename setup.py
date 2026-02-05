#!/usr/bin/env python3
"""
Setup Wizard for College Timetable Reminder System
Helps users configure their Twilio credentials and timetable
"""
import os
import sys
import json


def print_header():
    """Print setup wizard header"""
    print("=" * 70)
    print("🎓 College Timetable Reminder System - Setup Wizard")
    print("=" * 70)
    print()


def setup_env_file():
    """Guide user through .env file setup"""
    print("\n📝 Step 1: Twilio Configuration")
    print("-" * 70)
    
    if os.path.exists(".env"):
        print("⚠️  .env file already exists!")
        response = input("Do you want to overwrite it? (yes/no): ").strip().lower()
        if response != "yes":
            print("Keeping existing .env file.")
            return
    
    print("\nTo use this system, you need a Twilio account.")
    print("If you don't have one, sign up at: https://www.twilio.com/try-twilio")
    print()
    
    print("You'll need the following information:")
    print("1. Account SID (from Twilio Console Dashboard)")
    print("2. Auth Token (from Twilio Console Dashboard)")
    print("3. Twilio Phone Number (the number that will send messages)")
    print("4. Your Phone Number (where you'll receive notifications)")
    print()
    
    response = input("Do you have this information ready? (yes/no): ").strip().lower()
    if response != "yes":
        print("\n📋 Please gather this information and run setup.py again.")
        print("You can also manually edit .env.example and rename it to .env")
        return
    
    print("\nEnter your Twilio credentials:")
    account_sid = input("Account SID: ").strip()
    auth_token = input("Auth Token: ").strip()
    twilio_phone = input("Twilio Phone Number (e.g., +1234567890): ").strip()
    your_phone = input("Your Phone Number (e.g., +1234567890): ").strip()
    
    env_content = f"""# Twilio Credentials
TWILIO_ACCOUNT_SID={account_sid}
TWILIO_AUTH_TOKEN={auth_token}
TWILIO_PHONE_NUMBER={twilio_phone}

# Your phone number to receive notifications
YOUR_PHONE_NUMBER={your_phone}
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print("\n✅ .env file created successfully!")


def setup_timetable():
    """Guide user through timetable setup"""
    print("\n\n📅 Step 2: Timetable Configuration")
    print("-" * 70)
    
    if os.path.exists("timetable.json"):
        print("ℹ️  timetable.json already exists with sample data.")
        print("\nYou can:")
        print("1. Keep the sample data and edit it later")
        print("2. View the sample data format")
        print("3. Start with an empty timetable")
        
        choice = input("\nEnter your choice (1/2/3): ").strip()
        
        if choice == "1":
            print("Keeping existing timetable. You can edit timetable.json anytime.")
            return
        elif choice == "2":
            print("\nSample timetable format:")
            print("-" * 70)
            with open("timetable.json", "r") as f:
                print(f.read())
            print("-" * 70)
            return
        elif choice == "3":
            empty_timetable = {"classes": []}
            with open("timetable.json", "w") as f:
                json.dump(empty_timetable, f, indent=2)
            print("✅ Created empty timetable. Add your classes to timetable.json")
            return


def check_requirements():
    """Check if dependencies are installed"""
    print("\n\n📦 Step 3: Dependencies Check")
    print("-" * 70)
    
    try:
        import twilio
        import dotenv
        import schedule
        import pytz
        print("✅ All required packages are installed!")
    except ImportError as e:
        print(f"⚠️  Some packages are missing: {e}")
        print("\nTo install dependencies, run:")
        print("  pip install -r requirements.txt")
        return False
    
    return True


def run_demo():
    """Offer to run demo"""
    print("\n\n🎬 Step 4: Run Demo")
    print("-" * 70)
    
    response = input("Would you like to see a demo of the system? (yes/no): ").strip().lower()
    if response == "yes":
        print("\nRunning demo...\n")
        os.system("python demo.py")


def main():
    """Main setup wizard"""
    print_header()
    
    print("This wizard will help you set up the automated reminder system.")
    print()
    
    setup_env_file()
    setup_timetable()
    
    if check_requirements():
        run_demo()
        
        print("\n\n" + "=" * 70)
        print("✅ Setup Complete!")
        print("=" * 70)
        print("\nTo start the reminder system, run:")
        print("  python main.py")
        print("\nThe system will:")
        print("  • Send daily summaries at 07:00 AM IST")
        print("  • Send class reminders 10 minutes before each class")
        print("\nPress Ctrl+C to stop the system when it's running.")
        print("=" * 70)
    else:
        print("\n⚠️  Please install required packages first:")
        print("  pip install -r requirements.txt")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Setup cancelled by user.")
        sys.exit(0)
