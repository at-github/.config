#!/usr/bin/env python3
"""Print the i3 workspaces as JSON, now and on each change (for deflisten).

The tooltip lists the windows of each workspace (application icon and title),
or says it has none.
"""
import json

import i3ipc

# Icon of each workspace, by name; the others show their name
ICONS = {
    "1": "\U000f0644",
    "2": "\U000f0c11",
    "3": "\uf07c",
    "4": "\U000f0474",
    "5": "\U000f0d13",
    "6": "\U000f0a08",
    "7": "\uf444",
    "8": "\uf444",
    "9": "\uf444",
    "10": "\U000f0386",
}

# Icon of each application in the tooltips, by lowercase window class
# (colored emojis for Brave and kitty, Nerd Font glyphs otherwise); the others
# get a plain window
APPLICATION_ICONS = {
    "brave-browser": "🦁",
    "kitty": "🐱",
    "kodi": "\U000f0314",
    "org.gnome.evolution": "\U000f01ee",
    "evolution": "\U000f01ee",
    "ferdium": "\U000f0b79",
    "signal": "\U000f0369",
}
DEFAULT_APPLICATION_ICON = "\U000f08c6"


def window_line(window):
    icon = APPLICATION_ICONS.get((window.window_class or "").lower(), DEFAULT_APPLICATION_ICON)
    return f"{icon} {window.name}"


def print_workspaces(i3, _=None):
    # Windows of each workspace (icon and title), by name, for the tooltip
    titles = {
        workspace.name: [window_line(window) for window in workspace.leaves() if window.name]
        for workspace in i3.get_tree().workspaces()
    }
    workspaces = [
        {
            "num": ws.num,
            "icon": ICONS.get(ws.name, ws.name),
            "focused": ws.focused,
            "urgent": ws.urgent,
            "tooltip": "\n".join(titles.get(ws.name, [])) or "Aucune fenêtre",
        }
        for ws in i3.get_workspaces()
    ]
    print(json.dumps(workspaces, ensure_ascii=False), flush=True)


i3 = i3ipc.Connection(auto_reconnect=True)
i3.on(i3ipc.Event.WORKSPACE, print_workspaces)
# Windows opened, closed, moved or renamed: the tooltips change
for event in (i3ipc.Event.WINDOW_NEW, i3ipc.Event.WINDOW_CLOSE, i3ipc.Event.WINDOW_MOVE, i3ipc.Event.WINDOW_TITLE):
    i3.on(event, print_workspaces)
print_workspaces(i3)
i3.main()
