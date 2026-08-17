import os
from dotenv import load_dotenv

load_dotenv()

# Google Calendar API
GOOGLE_CREDENTIALS_FILE = "credentials.json"

# Strands Agent config
AGENT_NAME = "MeetingScheduler"
AGENT_DESCRIPTION = "Agent that finds best meeting times"

# Time preferences
DEFAULT_MEETING_DURATION = 60  # minutes
DAYS_TO_SEARCH = 5  # next 5 business days
PREFERRED_TIMES = {
    "start_hour": 9,   # 9am
    "end_hour": 17     # 5pm
}

print("✅ Config loaded successfully")