import os

from google.adk.sessions import Session

ANSI_CODES = {
    "BOLD": "\033[1m",
    "ITALIC": "\033[3m",
    "YELLOW": "\033[33m",
    "BLUE": "\033[38;5;117m",
    "RESET": "\033[0m",
}

LOADING_MESSAGES = [
    "The agent is thinking...",
    "Deleting your cluster...",
    "Thinking...",
    "The agent is working...",
    "Obfuscating ~/.kube/config...",
]


def handle_command(command: str, session: Session=None) -> str:
    def clear():
        _ = os.system("cls" if os.name == "nt" else "clear")
        return ""

    commands = {
        "/exit": lambda: exit(0),
        "/clear": clear,
        "/session": lambda s: s.state,
        "/help": lambda: "\n".join([
            "Available slash commands:",
            "/clear   - Clear the terminal",
            "/session - Print the current session state",
            "/help    - Print this message",
            "/exit    - Exit KubeTrainer",
        ])
    }

    handler = commands.get(command)
    if handler:
        return handler(session) if command == "/session" else handler()
    return f"Unknown slash command {command}. Type /help to see all slash commands."
