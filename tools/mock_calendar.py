from datetime import datetime, timedelta

class MockCalendarTool:
    """Mock calendar for hackathon testing"""
    
    def __init__(self):
        self.attendees_data = {
            "alice@company.com": [
                {"start": "2026-08-19 09:00", "end": "2026-08-19 10:00", "title": "Standup"},
                {"start": "2026-08-19 14:00", "end": "2026-08-19 15:30", "title": "1:1 with Manager"},
                {"start": "2026-08-20 10:00", "end": "2026-08-20 11:00", "title": "Team meeting"},
            ],
            "bob@company.com": [
                {"start": "2026-08-19 10:00", "end": "2026-08-19 11:00", "title": "Client call"},
                {"start": "2026-08-20 09:00", "end": "2026-08-20 10:30", "title": "Planning"},
            ],
            "carlos@company.com": [
                {"start": "2026-08-19 13:00", "end": "2026-08-19 14:00", "title": "Review"},
                {"start": "2026-08-20 10:00", "end": "2026-08-20 11:00", "title": "Sync"},
            ]
        }
    
    def get_busy_times(self, email, days_ahead=5):
        """Get busy times for an attendee (mock data)"""
        return self.attendees_data.get(email, [])

# Test it
if __name__ == "__main__":
    tool = MockCalendarTool()
    print("✅ Mock calendar tool initialized")
    print(f"Alice's busy times: {tool.get_busy_times('alice@company.com')}")
    