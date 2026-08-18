import sys
sys.path.insert(0, 'tools')

from flask import Flask, render_template, request, jsonify
from agent_interactive import MeetingSchedulerAgent
from email_tool import EmailTool

app = Flask(__name__)
agent = MeetingSchedulerAgent()

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/api/schedule', methods=['POST'])
def schedule_meeting():
    """Handle meeting scheduling request"""
    try:
        data = request.json
        meeting_request = data.get('request')
        initiator_email = data.get('email', 'user@company.com')
        
        # Get proposal from agent
        proposal = agent.handle_request(meeting_request, initiator_email)
        
        if 'error' in proposal:
            return jsonify({'error': proposal['error']}), 400
        
        # Send proposal email
        email_tool = EmailTool()
        email_tool.send_proposal_email(
            initiator_email,
            proposal['title'],
            proposal['attendees'],
            proposal['slots']
        )
        
        return jsonify({
            'status': 'proposal_sent',
            'proposal': proposal['proposal'],
            'slots': proposal['slots'],
            'title': proposal['title'],
            'attendees': proposal['attendees']
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/confirm', methods=['POST'])
def confirm_booking():
    """User confirms meeting booking"""
    try:
        data = request.json
        choice = data.get('choice')
        proposal_data = data.get('proposal_data')
        initiator_email = data.get('email', 'user@company.com')
        
        # Book meeting
        result = agent.confirm_booking(choice, proposal_data, initiator_email)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)