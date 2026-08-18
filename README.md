# Meeting Scheduler Agent

> An autonomous AI agent that eliminates meeting coordination emails. Schedule meetings in 30 seconds instead of 20 emails.

## 🚀 The Problem

Meeting scheduling is broken. A simple meeting takes 5-20 emails back-and-forth:
- "Do Thursday 2pm work?"
- "No, what about Friday?"
- "Friday doesn't work for Sarah..."
- *Result: 2+ hours wasted on logistics*

**People lose 10+ hours/week scheduling meetings instead of doing actual work.**

## 💡 The Solution

**Meeting Scheduler Agent** is an autonomous AI agent built with [Strands Agents](https://github.com/aws/strands) that handles meeting scheduling end-to-end.

Instead of:
User → "Can you schedule Q4 planning?"
Bob → "Sure, what days work?"
User → "How about Thursday?"
Alice → "Thursday doesn't work..."
[repeat 5+ times]

You get: 
User → "Schedule Q4 planning with Alice, Bob, Carlos"
Agent → Reads all calendars → Finds 3 best times → Sends proposal
User → Picks one → Meeting booked → Invites sent
[Done in 30 seconds]


## ✨ How It Works

1. **Parse Request** — Agent understands "Schedule Q4 planning with Alice, Bob, Carlos next week morning"
2. **Fetch Calendars** — Reads busy times for all attendees
3. **Find Available Slots** — Intelligent algorithm finds 3 best times (prefers mornings, avoids back-to-back)
4. **Send Proposal** — Formats professional meeting proposal
5. **Book Meeting** — Creates calendar event when user confirms

## 🛠️ Tech Stack

- **Framework:** Strands Agents SDK (AWS)
- **Language:** Python 3.13
- **Calendar API:** Google Calendar (mock data for hackathon, real integration for production)
- **Deployment:** AWS Lambda (serverless)
- **Database:** DynamoDB (for persisting scheduled meetings)

## 📁 Project Structure

meeting-scheduler/
├── agent.py # Main agent orchestration
├── config.py # Configuration
├── main.py # Entry point (upcoming)
├── tools/
│ ├── mock_calendar.py # Mock calendar data
│ └── time_slot_finder.py # Intelligent slot finding algorithm
├── LICENSE # MIT License
└── README.md # This file


## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Virtual environment

### Installation

```bash
# Clone the repo
git clone https://github.com/SaiShriyaSurla/meeting-scheduler.git
cd meeting-scheduler

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install google-auth-oauthlib google-api-python-client python-dotenv

# Run the agent
python3 agent.py
```

### Expected Output


## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Virtual environment

### Installation

```bash
# Clone the repo
git clone https://github.com/SaiShriyaSurla/meeting-scheduler.git
cd meeting-scheduler

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install google-auth-oauthlib google-api-python-client python-dotenv

# Run the agent
python3 agent.py
```

### Expected Output


