import sys
sys.path.insert(0, 'tools')

from mock_calendar import MockCalendarTool
from time_slot_finder import TimeSlotFinder
from email_tool import EmailTool
from datetime import datetime

class MeetingSchedulerAgent:
    """Autonomous agent that schedules meetings"""
    
    def __init__(self):
        self.calendar_tool = MockCalendarTool()
        self.slot_finder = TimeSlotFinder(duration_minutes=60)
        self.scheduled_meetings = []
    
    def handle_request(self, request_text, initiator_email):
        """Handle a meeting scheduling request"""
        print(f"\n🤖 Agent received request: {request_text}")
        
        # Parse the request
        parsed = self._parse_request(request_text)
        if not parsed:
            return {"error": "Could not parse meeting request"}
        
        print(f"✅ Parsed: {parsed['title']} with {parsed['attendees']}")
        
        # Fetch calendars for all attendees
        attendees_busy = {}
        for email in parsed['attendees']:
            busy_times = self.calendar_tool.get_busy_times(email)
            attendees_busy[email] = busy_times
            print(f"📅 Fetched {email}'s calendar: {len(busy_times)} busy slots")
        
        # Find available slots
        slots = self.slot_finder.find_available_slots(
            attendees_busy, 
            days_ahead=5, 
            num_options=3
        )
        
        if not slots:
            return {"error": "No available times found for all attendees"}
        
        print(f"✅ Found {len(slots)} available times")
        
        # Format response
        response = self._format_proposal(
            parsed['title'],
            parsed['attendees'],
            slots,
            initiator_email
        )
        
        return response
    
    def confirm_booking(self, choice, proposal_data, initiator_email):
        """User confirms choice (A/B/C) and agent books the meeting"""
        choice_map = {'A': 0, 'B': 1, 'C': 2, 'a': 0, 'b': 1, 'c': 2}
        
        if choice not in choice_map:
            return {"error": "Invalid choice. Please choose A, B, or C"}
        
        slot_index = choice_map[choice]
        selected_slot = proposal_data['slots'][slot_index]
        
        print(f"\n✅ User chose {choice}: {selected_slot['start']}")
        
        # Book the meeting
        meeting = {
            "title": proposal_data['title'],
            "attendees": proposal_data['attendees'],
            "time": selected_slot['start'],
            "booked_at": datetime.now().isoformat()
        }
        
        self.scheduled_meetings.append(meeting)
        
        # Send confirmation emails
        email_tool = EmailTool()
        email_tool.send_confirmation_email(
            proposal_data['attendees'],
            proposal_data['title'],
            selected_slot['start']
        )
        
        return {
            "status": "meeting_booked",
            "meeting": meeting,
            "message": f"✅ Meeting '{proposal_data['title']}' booked for {selected_slot['start']}"
        }
    
    def _parse_request(self, request_text):
        """Parse meeting request"""
        request_lower = request_text.lower()
        
        if "schedule" in request_lower:
            parts = request_text.split("with")
            if len(parts) >= 2:
                title = parts[0].replace("schedule", "").strip()
                attendees_text = parts[1].strip()
                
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
            letter = chr(64 + i)  # A, B, C
            proposal += f"\n  {letter}: {slot['start']} - {slot['end']}"
        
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
    
    print("🚀 Meeting Scheduler Agent Started (Interactive Mode)")
    print("=" * 60)
    
    # Step 1: Get meeting request
    request = "Schedule Q4 planning with Alice, Bob, and Carlos next week morning preferred"
    proposal_response = agent.handle_request(request, "you@company.com")
    
    print(proposal_response['proposal'])
    
    # Step 2: Send proposal email
    email_tool = EmailTool()
    email_tool.send_proposal_email(
        "you@company.com",
        proposal_response['title'],
        proposal_response['attendees'],
        proposal_response['slots']
    )
    
    # Step 3: User chooses
    print("\n" + "=" * 60)
    print("User Response:")
    user_choice = input("Pick your choice (A/B/C): ").strip()
    
    # Step 4: Agent books and sends confirmation
    booking_response = agent.confirm_booking(user_choice, proposal_response, "you@company.com")
    print(f"\n{booking_response['message']}")
    print(f"Attendees: {booking_response['meeting']['attendees']}")
    print(f"Time: {booking_response['meeting']['time']}")
    
    print("\n✅ Meeting scheduled successfully!")