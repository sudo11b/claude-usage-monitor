# Claude Usage Monitor

A lightweight macOS desktop app that displays the Claude.ai usage page in a native WebKit window with auto-refresh every 60 seconds.

## Features
- Auto-refreshes every 60 seconds via Python-side `load_url()` (CSP-safe)
- Countdown timer in the window title bar
- macOS menu bar: "Toggle Pin (Always on Top)" and "Refresh Now"
- Keeps login session alive with `private_mode=False`

## Requirements
- macOS
- Python 3.13+
- pywebview 6.1+

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install pywebview
python claude_usage_monitor.py
```

## Launching as a macOS App
Wrap with Automator (Application > Run Shell Script):
- Shell: `/bin/zsh`
- Pass input: as arguments
- Script: `source ~/Built\ with\ Claude/claude-monitor/venv/bin/activate && python ~/Built\ with\ Claude/claude-monitor/claude_usage_monitor.py`
