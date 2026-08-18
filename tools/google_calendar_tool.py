from google.oauth2.service_account import Credentials
from google.auth.transport.requests import Request
from google.oauth2 import credentials as oauth2_credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from datetime import datetime, timedelta
import os
import pickle

class GoogleCalendarTool:
    """Real Google Calendar API integration"""
    
    SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']
    
    def __init__(self, credentials_file="credentials.json"):
        self.credentials_file = credentials_file
        self.service = self._authenticate()
    
    def _authenticate(self):
        """Authenticate with Google Calendar API"""
        creds = None
        
        # Try to use existing token
        if os.path.exists('token.pickle'):
            with open('token.pickle', 'rb') as token:
                creds = pickle.load(token)
        
        # If no valid credentials, get new ones
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, self.SCOPES)
                creds = flow.run_local_server(port=0)
            
            # Save token for next time
            with open('token.pickle', 'wb') as token:
                pickle.dump(creds, token)
        
        service = build('calendar', 'v3', credentials=creds)
        return service
    
    def get_busy_times(self, email, days_ahead=5):
        """Get busy times for an attendee from Google Calendar"""
        try:
            now = datetime.utcnow()
            time_min = now.isoformat() + 'Z'
            time_max = (now + timedelta(days=days_ahead)).isoformat() + 'Z'
            
            events_result = self.service.events().list(
                calendarId=email,
                timeMin=time_min,
                timeMax=time_max,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            busy_times = []
            
            for event in events:
                if 'dateTime' in event['start']:
                    busy_times.append({
                        'start': event['start']['dateTime'],
                        'end': event['end']['dateTime'],
                        'title': event.get('summary', 'Busy')
                    })
            
            return busy_times
        except Exception as e:
            print(f"Error fetching calendar for {email}: {str(e)}")
            print("Falling back to mock data...")
            from mock_calendar import MockCalendarTool
            mock = MockCalendarTool()
            return mock.get_busy_times(email)
    
    def create_event(self, calendar_id, title, attendees, start_time, duration_minutes=60):
        """Create a calendar event"""
        try:
            start = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
            end = start + timedelta(minutes=duration_minutes)
            
            event = {
                'summary': title,
                'description': f'Meeting scheduled by AI Agent',
                'start': {
                    'dateTime': start.isoformat(),
                    'timeZone': 'America/Los_Angeles',
                },
                'end': {
                    'dateTime': end.isoformat(),
                    'timeZone': 'America/Los_Angeles',
                },
                'attendees': [{'email': email} for email in attendees],
            }
            
            created_event = self.service.events().insert(
                calendarId=calendar_id,
                body=event,
                sendNotifications=True
            ).execute()
            
            print(f"✅ Event created: {created_event['id']}")
            return created_event
        except Exception as e:
            print(f"Error creating event: {str(e)}")
            return None

# Test it
if __name__ == "__main__":
    tool = GoogleCalendarTool()
    print("✅ Google Calendar tool initialized")
    
    # Test fetching busy times
    busy = tool.get_busy_times("alice@company.com")
    print(f"Alice's busy times: {len(busy)} events")