"""
Bounty Hunter Agent - Auto-discovers and displays bounties from Owocki Bot
A simple Flask app for finding and claiming crypto bounties.
"""

from flask import Flask, render_template, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

BOUNTY_API_URL = "https://bounty.owockibot.xyz/bounties"


def fetch_bounties():
    """Fetch bounties from the Owocki Bot API."""
    try:
        response = requests.get(BOUNTY_API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching bounties: {e}")
        return []


def parse_reward(reward_str):
    """Extract numeric value from reward string for sorting."""
    if not reward_str:
        return 0
    try:
        # Remove currency symbols and text, extract number
        cleaned = ''.join(c for c in str(reward_str) if c.isdigit() or c == '.')
        return float(cleaned) if cleaned else 0
    except (ValueError, TypeError):
        return 0


def filter_open_bounties(bounties):
    """Filter for open, unclaimed bounties and sort by reward (highest first)."""
    open_bounties = []

    for bounty in bounties:
        # Check if bounty is open/unclaimed
        status = bounty.get('status', '').lower()
        claimed = bounty.get('claimed', False)
        assignee = bounty.get('assignee')

        # Consider bounty open if status is 'open' or not claimed/assigned
        is_open = (
            status in ['open', 'available', ''] and
            not claimed and
            not assignee
        )

        if is_open:
            open_bounties.append(bounty)

    # Sort by reward (highest first)
    open_bounties.sort(key=lambda b: parse_reward(b.get('reward', 0)), reverse=True)

    return open_bounties


@app.route('/')
def index():
    """Main page showing open bounties."""
    bounties = fetch_bounties()
    open_bounties = filter_open_bounties(bounties)

    return render_template(
        'index.html',
        bounties=open_bounties,
        total_count=len(bounties),
        open_count=len(open_bounties),
        last_updated=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )


@app.route('/api/bounties')
def api_bounties():
    """API endpoint returning open bounties as JSON."""
    bounties = fetch_bounties()
    open_bounties = filter_open_bounties(bounties)

    return jsonify({
        'total': len(bounties),
        'open': len(open_bounties),
        'bounties': open_bounties
    })


@app.route('/api/refresh')
def refresh():
    """Force refresh bounties from API."""
    bounties = fetch_bounties()
    open_bounties = filter_open_bounties(bounties)

    return jsonify({
        'success': True,
        'total': len(bounties),
        'open': len(open_bounties)
    })


if __name__ == '__main__':
    print("Starting Bounty Hunter Agent...")
    print(f"Fetching bounties from: {BOUNTY_API_URL}")
    app.run(host='0.0.0.0', port=5000, debug=True)
