#!/usr/bin/env python3
"""
Claude Usage Monitor
====================
A lightweight macOS app that displays your Claude.ai usage stats
in a native WebKit window and auto-refreshes every 60 seconds.

Requirements:
    pip install pywebview

Usage:
    python claude_usage_monitor.py

Controls:
    Use the "Monitor" menu at the top of the screen:
      - Toggle Pin (always-on-top)
      - Refresh Now
"""

import webview
import webview.menu as wm
import threading
import time
import sys

# ── Configuration ──────────────────────────────────────────────
REFRESH_INTERVAL = 60  # seconds between refreshes
CLAUDE_URL = "https://claude.ai/settings/usage"
WINDOW_TITLE = "Claude Usage Monitor"
WINDOW_WIDTH = 520
WINDOW_HEIGHT = 700


class UsageMonitor:
    """Manages auto-refresh and pin toggle."""

    def __init__(self):
        self.window = None
        self.pinned = False
        self._stop = threading.Event()
        self._countdown = REFRESH_INTERVAL

    def set_window(self, window):
        self.window = window

    def toggle_pin(self):
        if not self.window:
            return
        self.pinned = not self.pinned
        self.window.on_top = self.pinned
        state = "PINNED" if self.pinned else "UNPINNED"
        print(f"[{time.strftime('%H:%M:%S')}] {state}")
        self._update_title()

    def do_reload(self):
        if not self.window:
            return
        self._countdown = REFRESH_INTERVAL
        try:
            self.window.load_url(CLAUDE_URL)
            print(f"[{time.strftime('%H:%M:%S')}] Refreshed ✓")
        except Exception as e:
            print(f"[{time.strftime('%H:%M:%S')}] Refresh error: {e}")

    def _update_title(self):
        try:
            pin = "📌 " if self.pinned else ""
            self.window.set_title(f"{pin}{WINDOW_TITLE} — {self._countdown}s")
        except Exception:
            pass

    def run_loop(self):
        time.sleep(5)
        print(f"[{time.strftime('%H:%M:%S')}] Auto-refresh active (every {REFRESH_INTERVAL}s)")
        print(f"[{time.strftime('%H:%M:%S')}] Use the 'Monitor' menu to pin/unpin or refresh")

        while not self._stop.is_set():
            self._stop.wait(1)
            if self._stop.is_set():
                break
            self._countdown -= 1
            self._update_title()
            if self._countdown <= 0:
                self.do_reload()

    def stop(self):
        self._stop.set()


# ── Global monitor instance (needed for menu callbacks) ────────
monitor = UsageMonitor()


def menu_toggle_pin():
    monitor.toggle_pin()


def menu_refresh_now():
    threading.Thread(target=monitor.do_reload, daemon=True).start()


def main():
    print("=" * 50)
    print("  Claude Usage Monitor")
    print("=" * 50)
    print(f"  URL:      {CLAUDE_URL}")
    print(f"  Refresh:  Every {REFRESH_INTERVAL}s (auto)")
    print("=" * 50)
    print()

    # Build the menu bar
    menu_items = [
        wm.Menu(
            'Monitor',
            [
                wm.MenuAction('Toggle Pin (Always on Top)', menu_toggle_pin),
                wm.MenuSeparator(),
                wm.MenuAction('Refresh Now', menu_refresh_now),
            ]
        )
    ]

    window = webview.create_window(
        title=WINDOW_TITLE,
        url=CLAUDE_URL,
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
        resizable=True,
        on_top=False,
        text_select=True,
    )

    monitor.set_window(window)

    def on_shown():
        threading.Thread(target=monitor.run_loop, daemon=True, name="monitor").start()

    window.events.shown += on_shown

    webview.start(
        menu=menu_items,
        debug=False,
        private_mode=False,
    )

    monitor.stop()
    print("\nClosed. Goodbye!")


if __name__ == "__main__":
    main()
