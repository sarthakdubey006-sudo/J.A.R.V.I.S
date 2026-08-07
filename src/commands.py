from src.apps import AppLauncher
from src.browser import Browser
from src.parser import CommandParser
from src.ai.ai_m import AI

class CommandDispatcher:

    def __init__(self):

        self.parser = CommandParser()

        self.ai = AI()

        self.exit_commands = {
            "quit",
            "exit",
            "exit."
            "bye",
            "goodbye",
            "shutdown jarvis",
            "power off",
            "sleep"
        }

    def execute(self, command):

        command = command.lower().strip()

        # Exit Commands
        if command in self.exit_commands:
            return False, "Powering down. Goodbye, Boss."

        # Parse the command
        verb, target = self.parser.parse(command)

        if verb:

            # Try opening an application
            if AppLauncher.open_app(target):
                return True, f"Opening {target}."

            # Try opening a website
            if Browser.open_website(target):
                return True, f"Opening {target}."


        response = self.ai.ask(command)
        return True, response