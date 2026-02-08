# Bounty Hunter Agent

A simple Python app that auto-discovers and displays crypto bounties from the Owocki Bot bounty board.

## Quick Start (1-Click Deploy)

### Option 1: Run on Replit

1. Click the button below to fork this template:

[![Run on Replit](https://replit.com/badge/github/YOUR_USERNAME/bounty-hunter-agent)](https://replit.com/@YOUR_USERNAME/bounty-hunter-agent)

2. Click the green **Run** button
3. Your bounty hunter is live!

### Option 2: Run Locally

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/bounty-hunter-agent.git
cd bounty-hunter-agent

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

Open http://localhost:5000 in your browser.

## Features

- Auto-fetches bounties from [bounty.owockibot.xyz](https://bounty.owockibot.xyz/bounties)
- Shows only open, unclaimed bounties
- Sorts by reward (highest first)
- Clean, modern web interface
- JSON API endpoint for integrations

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `/` | Web interface with bounty listings |
| `/api/bounties` | JSON response with all open bounties |
| `/api/refresh` | Force refresh bounty data |

## How It Works

1. The app fetches bounty data from the Owocki Bot API
2. Filters for bounties that are:
   - Status: "open" or "available"
   - Not claimed
   - No assignee
3. Sorts by reward value (highest first)
4. Displays in a clean web interface

## Customization

### Change the Bounty Source

Edit `main.py` and update the `BOUNTY_API_URL`:

```python
BOUNTY_API_URL = "https://your-bounty-api.com/bounties"
```

### Modify Filtering Logic

The `filter_open_bounties()` function in `main.py` controls which bounties are shown. Customize the status checks as needed.

## Project Structure

```
bounty-hunter-agent/
├── main.py              # Flask app with bounty logic
├── templates/
│   └── index.html       # Web interface
├── .replit              # Replit run configuration
├── replit.nix           # Nix packages for Replit
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## Tech Stack

- **Python 3.11** - Programming language
- **Flask** - Web framework
- **Requests** - HTTP client for API calls
- **Jinja2** - Templating (included with Flask)

## Contributing

1. Fork the repo
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - feel free to use this for any purpose!

---

Built for [Owocki Bot Bounty #102](https://bounty.owockibot.xyz)
