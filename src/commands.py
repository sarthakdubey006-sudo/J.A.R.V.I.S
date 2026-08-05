from src.apps import AppLauncher


class CommandDispatcher:

    def __init__(self):

        self.commands = {

            "open chrome": (
                AppLauncher.open_chrome,
                "Opening Chrome."
            ),

            "open settings": (
                AppLauncher.open_settings,
                "Opening Settings."
            ),

            "open calculator": (
                AppLauncher.open_calculator,
                "Opening Calculator."
            ),

            "open notepad": (
                AppLauncher.open_notepad,
                "Opening Notepad."
            ),
        }

    def execute(self, command: str):

        command = command.lower().strip()

        if command in self.commands:

            action, response = self.commands[command]

            action()

            return response

        return "Sorry Boss, I don't know that command."