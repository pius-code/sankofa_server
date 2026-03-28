# Sankofa Server

> "Sankofa" — an Akan word meaning *"go back for it"*. Learn from the past to move forward.

Sankofa is a **multi-agent MCP (Model Context Protocol) server** that connects people based on shared struggles. AI agents use it to find, match, and check in on users who share similar emotional journeys — building a supportive peer community.

---

## What It Does

- **Match users** by shared struggles (anxiety, grief, burnout, etc.)
- **Store user profiles** with their personal stories
- **Send WhatsApp check-ins** to users in the network
- Exposes all of this as **MCP tools** that any AI agent (like Claude) can call

---

## Requirements

- Python **3.13+**
- [uv](https://docs.astral.sh/uv/) *(recommended)* or pip
- [ngrok](https://ngrok.com/) for exposing the server publicly

---

## Installation

### Option A — Using `uv` (recommended)

```bash
# Install uv if you don't have it
pip install uv

# Install dependencies
uv sync

# Run the server
uv run main.py
```

### Option B — Using `pip`

```bash
# Create and activate a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac / Linux
source .venv/bin/activate

# Install dependencies
pip install fastmcp

# Run the server
python main.py
```

You should see:
```
Hello from glabs-server!
```

The server is now running on **http://localhost:8000** by default.

---

## Exposing the Server with ngrok

ngrok creates a public URL that tunnels to your local server — this is what your AI client needs.

### Step 1 — Install ngrok

Download from [ngrok.com/download](https://ngrok.com/download) or install via terminal:

```bash
# Mac (Homebrew)
brew install ngrok

# Windows (via Chocolatey)
choco install ngrok

# Or download the binary directly from ngrok.com
```

### Step 2 — Authenticate ngrok (first time only)

Sign up at [ngrok.com](https://ngrok.com), grab your auth token, then run:

```bash
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

### Step 3 — Start the tunnel

While your server is running, open a **second terminal** and run:

```bash
ngrok http 8000
```

You'll see output like this:

```
Forwarding    https://a1b2-123-456-789.ngrok-free.app -> http://localhost:8000
```

Copy that `https://...ngrok-free.app` URL — that's your public server link.

---

## Connecting the Client

Open the client file `claude_LLM.py` and paste your ngrok URL where the server URL is set:

```python
# claude_LLM.py

SERVER_URL = "https://a1b2-123-456-789.ngrok-free.app"  # <-- paste your ngrok URL here
```

> **Note:** ngrok free tier generates a new URL every time you restart it. Update `claude_LLM.py` with the new URL each session, or upgrade to a paid ngrok plan for a fixed URL.

---

## Available MCP Tools

Once connected, AI agents can call these tools:

| Tool | Description |
|------|-------------|
| `get_all_user_profiles` | Fetch all users in the Sankofa network |
| `add_user_profile_to_network` | Add a new user with their story and struggles |
| `send_whatsapp_message` | Send a WhatsApp message to a user by their ID |

### Example — Adding a User

```json
{
  "id": "+233244567890",
  "user_name": "Ama Owusu",
  "user_struggles": ["grief", "loneliness", "anxiety"],
  "user_story": "I lost my father last year and the silence at home became unbearable. I pushed everyone away thinking I was protecting them. I am slowly learning that healing does not mean forgetting."
}
```

---

## Project Structure

```
sankofa_server/
├── main.py               # Entry point — starts the MCP server
├── core/
│   └── fastmcp.py        # FastMCP server instance
├── tools/
│   └── sankofa_tool.py   # MCP tool definitions
├── utils/
│   ├── database.py       # In-memory user database
│   └── db_repo.py        # Database helper functions
└── pyproject.toml        # Project config and dependencies
```

---

## Quick Start Checklist

- [ ] Run `uv sync` or `pip install fastmcp`
- [ ] Start the server: `uv run main.py` or `python main.py`
- [ ] In a new terminal: `ngrok http 8000`
- [ ] Copy the ngrok `https://` URL
- [ ] Paste it into `claude_LLM.py` as the `SERVER_URL`
- [ ] Run your client and start connecting people
