from datetime import datetime

class EmailTool:
    """Send meeting proposal and confirmation emails"""
    
    def __init__(self):
        # In production, this would use Gmail API
        # For hackathon, we'll log emails to console and file
        self.sent_emails = []
    
    def send_proposal_email(self, to_email, meeting_title, attendees, slots):
        """Send meeting proposal email"""
        
        email_body = f"""
Hi,

I found the best times for your meeting:

Meeting: {meeting_title}
Attendees: {', '.join(attendees)}

Available Options:
"""
        for i, slot in enumerate(slots, 1):
            letter = chr(64 + i)  # A, B, C
            email_body += f"\n{letter}) {slot['start']} - {slot['end']}"
        
        email_body += """

Please reply with your choice (A, B, or C) to confirm.

Best regards,
Meeting Scheduler Agent
Powered by Strands Agents
"""
        
        email_record = {
            "to": to_email,
            "subject": f"Meeting Proposal: {meeting_title}",
            "body": email_body,
            "sent_at": datetime.now().isoformat(),
            "type": "proposal"
        }
        
        self.sent_emails.append(email_record)
        self._log_email(email_record)
        
        print(f"📧 Proposal email sent to {to_email}")
        return True
    
    def send_confirmation_email(self, attendees, meeting_title, meeting_time):
        """Send meeting confirmation email to all attendees"""
        
        for attendee in attendees:
            email_body = f"""
Your meeting has been scheduled!

Meeting: {meeting_title}
Time: {meeting_time}
Attendees: {', '.join(attendees)}

Calendar invite attached.

Best regards,
Meeting Scheduler Agent
Powered by Strands Agents
"""
            
            email_record = {
                "to": attendee,
                "subject": f"Confirmed: {meeting_title}",
                "body": email_body,
                "sent_at": datetime.now().isoformat(),
                "type": "confirmation"
            }
            
            self.sent_emails.append(email_record)
            self._log_email(email_record)
            
            print(f"✅ Confirmation email sent to {attendee}")
        
        return True
    
    def _log_email(self, email_record):
        """Log email to file for tracking"""
        with open("email_log.txt", "a") as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"To: {email_record['to']}\n")
            f.write(f"Subject: {email_record['subject']}\n")
            f.write(f"Sent: {email_record['sent_at']}\n")
            f.write(f"Type: {email_record['type']}\n")
            f.write(f"\n{email_record['body']}\n")

# Test it
if __name__ == "__main__":
    tool = EmailTool()
    
    print("✅ Email tool initialized")
    
    # Test proposal email
    tool.send_proposal_email(
        "you@company.com",
        "Q4 Planning",
        ["alice@company.com", "bob@company.com"],
        [
            {"start": "Mon Aug 17, 10:00 AM", "end": "11:00 AM"},
            {"start": "Mon Aug 17, 11:00 AM", "end": "12:00 PM"},
        ]
    )
    
    # Test confirmation email
    tool.send_confirmation_email(
        ["alice@company.com", "bob@company.com"],
        "Q4 Planning",
        "Mon Aug 17, 10:00 AM"
    )
    
    print(f"\nTotal emails sent: {len(tool.sent_emails)}")