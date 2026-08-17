from datetime import datetime, timedelta
from collections import defaultdict
from mock_calendar import MockCalendarTool

class TimeSlotFinder:
    """Find available meeting slots for multiple attendees"""
    
    def __init__(self, duration_minutes=60, working_hours=(9, 17)):
        self.duration_minutes = duration_minutes
        self.start_hour, self.end_hour = working_hours
    
    def find_available_slots(self, attendees_busy_times, days_ahead=5, num_options=3):
        """
        Find available time slots that work for everyone
        
        Args:
            attendees_busy_times: dict like {email: [busy_periods]}
            days_ahead: how many days to search
            num_options: number of time slot options to return
        
        Returns:
            list of available time slots with scores
        """
        available_slots = []
        now = datetime.now()
        
        # Check each 1-hour slot for the next N days
        for day_offset in range(days_ahead):
            current_date = now + timedelta(days=day_offset)
            
            # Skip weekends
            if current_date.weekday() >= 5:  # Saturday = 5, Sunday = 6
                continue
            
            for hour in range(self.start_hour, self.end_hour):
                slot_start = current_date.replace(hour=hour, minute=0, second=0, microsecond=0)
                slot_end = slot_start + timedelta(minutes=self.duration_minutes)
                
                # Check if slot is free for ALL attendees
                if self._is_slot_free_for_all(slot_start, slot_end, attendees_busy_times):
                    score = self._score_slot(slot_start)
                    available_slots.append({
                        "start": slot_start.strftime("%a %b %d, %I:%M %p"),
                        "end": slot_end.strftime("%I:%M %p"),
                        "datetime_start": slot_start,
                        "score": score
                    })
        
        # Sort by score and return top options
        available_slots.sort(key=lambda x: x['score'], reverse=True)
        return available_slots[:num_options]
    
    def _is_slot_free_for_all(self, slot_start, slot_end, attendees_busy_times):
        """Check if slot is free for everyone"""
        for email, busy_times in attendees_busy_times.items():
            for busy in busy_times:
                busy_start = datetime.strptime(busy['start'], "%Y-%m-%d %H:%M")
                busy_end = datetime.strptime(busy['end'], "%Y-%m-%d %H:%M")
                
                # Check for overlap
                if slot_start < busy_end and slot_end > busy_start:
                    return False
        return True
    
    def _score_slot(self, slot_start):
        """Score a slot (higher is better)"""
        score = 0
        
        # Prefer mornings (9am-12pm)
        if slot_start.hour < 12:
            score += 10
        
        # Prefer earlier days
        days_from_now = (slot_start.date() - datetime.now().date()).days
        score += max(0, 5 - days_from_now)
        
        # Prefer 10am-4pm range
        if 10 <= slot_start.hour < 16:
            score += 5
        
        return score

# Test it
if __name__ == "__main__":
    from mock_calendar import MockCalendarTool
    
    mock = MockCalendarTool()
    finder = TimeSlotFinder(duration_minutes=60)
    
    attendees = {
        "alice@company.com": mock.get_busy_times("alice@company.com"),
        "bob@company.com": mock.get_busy_times("bob@company.com"),
        "carlos@company.com": mock.get_busy_times("carlos@company.com"),
    }
    
    slots = finder.find_available_slots(attendees, days_ahead=5, num_options=3)
    
    print("✅ Time slot finder initialized")
    print(f"Found {len(slots)} available slots:")
    for i, slot in enumerate(slots, 1):
        print(f"  Option {i}: {slot['start']} - {slot['end']} (score: {slot['score']})")
