from src.apps import AppLauncher
from src.browser import Browser


class CommandDispatcher:

    def execute(self, command):

        command = command.lower().strip()

        if command.startswith("open "):

            target = command.replace("open ", "", 1)

            # Try opening an application
            if AppLauncher.open_app(target):
                return f"Opening {target}"

            # Try opening a website
            if Browser.open_website(target):
                return f"Opening {target}"

            return f"I couldn't find {target}"

        return "Sorry Boss, I don't know that command."