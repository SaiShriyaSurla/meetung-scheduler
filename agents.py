import sys
sys.path.insert(0, 'tools')

from mock_calendar import MockCalendarTool
from time_slot_finder import TimeSlotFinder
from datetime import datetime

class MeetingSchedulerAgent:
    """Autonomous agent that schedules meetings"""
    
    def __init__(self):
        self.calendar_tool = MockCalendarTool()
        self.slot_finder = TimeSlotFinder(duration_minutes=60)
        self.scheduled_meetings = []
    
    def handle_request(self, request_text, initiator_email):
        """
        Handle a meeting scheduling request
        
        Example: "Schedule Q4 planning with Alice, Bob, Carlos next week morning preferred"
        """
        print(f"\n🤖 Agent received request: {request_text}")
        
        # Step 1: Parse the request
        parsed = self._parse_request(request_text)
        if not parsed:
            return {"error": "Could not parse meeting request"}
        
        print(f"✅ Parsed: {parsed['title']} with {parsed['attendees']}")
        
        # Step 2: Fetch calendars for all attendees
        attendees_busy = {}
        for email in parsed['attendees']:
            busy_times = self.calendar_tool.get_busy_times(email)
            attendees_busy[email] = busy_times
            print(f"📅 Fetched {email}'s calendar: {len(busy_times)} busy slots")
        
        # Step 3: Find available slots
        slots = self.slot_finder.find_available_slots(
            attendees_busy, 
            days_ahead=5, 
            num_options=3
        )
        
        if not slots:
            return {"error": "No available times found for all attendees"}
        
        print(f"✅ Found {len(slots)} available times")
        
        # Step 4: Format response
        response = self._format_proposal(
            parsed['title'],
            parsed['attendees'],
            slots,
            initiator_email
        )
        
        return response
    
    def _parse_request(self, request_text):
        """Parse meeting request (simplified)"""
        # In a real agent, this would use NLP
        # For hackathon, we'll use simple pattern matching
        
        request_lower = request_text.lower()
        
        # Extract title (word after "schedule")
        if "schedule" in request_lower:
            parts = request_text.split("with")
            if len(parts) >= 2:
                title = parts[0].replace("schedule", "").strip()
                attendees_text = parts[1].strip()
                
                # Simple attendee extraction
                attendees = []
                if "alice" in attendees_text.lower():
                    attendees.append("alice@company.com")
                if "bob" in attendees_text.lower():
                    attendees.append("bob@company.com")
                if "carlos" in attendees_text.lower():
                    attendees.append("carlos@company.com")
                
                if attendees:
                    return {
                        "title": title,
                        "attendees": attendees
                    }
        
        return None
    
    def _format_proposal(self, title, attendees, slots, initiator_email):
        """Format the meeting proposal"""
        proposal = f"""
📧 Meeting Proposal
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Title: {title}
Attendees: {', '.join(attendees)}

Best times found:
"""
        for i, slot in enumerate(slots, 1):
            proposal += f"\n  Option {i}: {slot['start']} - {slot['end']}"
        
        proposal += "\n\nReply with your choice (A, B, or C) to confirm."
        
        return {
            "status": "proposal_sent",
            "proposal": proposal,
            "slots": slots,
            "attendees": attendees,
            "title": title
        }

# Test it
if __name__ == "__main__":
    agent = MeetingSchedulerAgent()
    
    print("🚀 Meeting Scheduler Agent Started")
    print("=" * 50)
    
    # Example request
    request = "Schedule Q4 planning with Alice, Bob, and Carlos next week morning preferred"
    response = agent.handle_request(request, "you@company.com")
    
    print(response['proposal'])
    print("\n✅ Agent completed successfully!")