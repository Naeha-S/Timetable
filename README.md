# 🎓 College Timetable Reminder System

An automated reminder system that helps manage college schedules, class locations, deadlines, and availability coordination using Twilio messaging.

## ✨ Features

- **📅 Daily Morning Summary**: Automatically sends a comprehensive schedule summary at 07:00 AM IST every day
  - All classes scheduled for the day
  - Class timings and locations
  - Free time gaps between classes

- **🔔 Class Reminder Alerts**: Sends notifications 10 minutes before each scheduled class
  - Class name and time
  - Classroom location
  - Timely reminders to never miss a class

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- A Twilio account ([Sign up here](https://www.twilio.com/try-twilio))
- A phone number that can receive SMS

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Naeha-S/Timetable.git
   cd Timetable
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your environment**
   
   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your Twilio credentials:
   ```
   TWILIO_ACCOUNT_SID=your_account_sid_here
   TWILIO_AUTH_TOKEN=your_auth_token_here
   TWILIO_PHONE_NUMBER=+1234567890
   YOUR_PHONE_NUMBER=+1234567890
   ```

4. **Customize your timetable**
   
   Edit `timetable.json` to add your class schedule:
   ```json
   {
     "classes": [
       {
         "day": "Monday",
         "name": "Data Structures",
         "time": "09:00",
         "end_time": "10:30",
         "location": "Room 101, CS Building"
       }
     ]
   }
   ```

5. **Run the application**
   ```bash
   python main.py
   ```

## 📋 Configuration

### Twilio Setup

1. Go to [Twilio Console](https://console.twilio.com/)
2. Get your Account SID and Auth Token from the dashboard
3. Get a Twilio phone number (or use your existing one)
4. Add these credentials to your `.env` file

### Timetable Configuration

The `timetable.json` file contains your class schedule. Each class entry requires:

- `day`: Day of the week (Monday, Tuesday, etc.)
- `name`: Class name
- `time`: Start time in 24-hour format (HH:MM)
- `end_time`: End time in 24-hour format (HH:MM)
- `location`: Classroom or building location

## 📱 Message Examples

### Daily Morning Summary (7:00 AM)
```
☀️ Good Morning! Here's your schedule for today:

1. Data Structures
   ⏰ 09:00 - 10:30
   📍 Room 101, CS Building

2. Database Management
   ⏰ 11:00 - 12:30
   📍 Room 205, IT Building

⏳ Free time gaps:
   • 10:30 - 11:00 (30 minutes)
```

### Class Reminder (10 minutes before)
```
🔔 Class Reminder!

📚 Data Structures
⏰ Starts at 09:00
📍 Room 101, CS Building

⚡ Class starts in 10 minutes!
```

## 🏗️ Project Structure

```
Timetable/
├── main.py                    # Application entry point
├── timetable_manager.py       # Timetable data management
├── notification_service.py    # Twilio SMS integration
├── scheduler.py               # Job scheduling logic
├── timetable.json            # Your class schedule data
├── requirements.txt          # Python dependencies
├── .env.example             # Example environment configuration
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## 🛠️ Development

### Running Tests

The system includes built-in error handling and logging. Monitor the console output to ensure everything is working correctly.

### Adding New Features

The modular design makes it easy to extend:
- **TimetableManager**: Handles schedule data and queries
- **NotificationService**: Manages message sending via Twilio
- **ReminderScheduler**: Controls timing and scheduling logic

## 🔒 Security Notes

- Never commit your `.env` file to version control
- Keep your Twilio credentials secure
- Use environment variables for all sensitive data

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📧 Support

For issues or questions:
1. Check the [Twilio documentation](https://www.twilio.com/docs)
2. Review the console logs for error messages
3. Open an issue in this repository

---

Made with ❤️ for college students who want to stay organized!