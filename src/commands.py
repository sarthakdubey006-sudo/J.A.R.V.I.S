from src.apps import AppLauncher
from src.browser import Browser
from src.parser import CommandParser
from src.ai.ai_m import AI
from src.os import SystemController
from src.files import FileManager


class CommandDispatcher:

    def __init__(self):

        self.parser = CommandParser()

        self.ai = AI()

        self.pending_action = None

        self.exit_commands = {
            "quit",
            "exit",
            "exit.",
            "bye",
            "goodbye",
            "shutdown jarvis",
            "power off",
            "sleep"
        }

    def execute(self, command):

        command = command.lower().strip()

        # -------------------------
        # Confirmation handling
        # -------------------------

        if self.pending_action:

            if command in {
                "yes",
                "yeah",
                "yep",
                "confirm",
                "do it"
            }:

                action = self.pending_action

                self.pending_action = None

                return True, action()

            if command in {
                "no",
                "nope",
                "cancel",
                "don't",
                "dont"
            }:

                self.pending_action = None

                return True, "Cancelled, Boss."

        # -------------------------
        # Exit commands
        # -------------------------

        if command in self.exit_commands:

            return False, "Powering down. Goodbye, Boss."

        # -------------------------
        # OS commands
        # -------------------------

        if command in {"volume up", "increase volume"}:

            SystemController.volume_up()

            return True, "Volume increased, Boss."

        if command in {"volume down", "decrease volume"}:

            SystemController.volume_down()

            return True, "Volume decreased, Boss."

        if command in {"mute", "mute volume"}:

            SystemController.mute()

            return True, "Volume muted, Boss."

        if command in {
            "battery",
            "battery status",
            "check battery",
            "what is my battery"
        }:

            return True, SystemController.battery_status()

        if command in {
            "screenshot",
            "take screenshot",
            "take a screenshot",
            "capture screen"
        }:

            return True, SystemController.screenshot()

        if command in {
            "brightness up",
            "increase brightness"
        }:

            return True, SystemController.brightness_up()

        if command in {
            "brightness down",
            "decrease brightness"
        }:

            return True, SystemController.brightness_down()

        if command in {
            "brightness",
            "brightness status",
            "check brightness"
        }:

            return True, SystemController.brightness_status()

        if command in {
            "minimize",
            "minimize window"
        }:

            return True, SystemController.minimize_window()

        if command in {
            "maximize",
            "maximize window"
        }:

            return True, SystemController.maximize_window()

        if command in {
            "open task manager",
            "task manager"
        }:

            SystemController.open_task_manager()

            return True, "Opening Task Manager, Boss."

        if command in {
            "open settings",
            "settings"
        }:

            SystemController.open_settings()

            return True, "Opening Settings, Boss."

        if command in {
            "lock",
            "lock computer",
            "lock pc"
        }:

            SystemController.lock()

            return True, "Locking the computer, Boss."

        # -------------------------
        # Dangerous OS commands
        # -------------------------

        if command in {
            "close window",
            "close active window",
            "close this window"
        }:

            self.pending_action = SystemController.close_window

            return True, (
                "You're about to close the active window. "
                "Confirm?"
            )
        if command.startswith("create folder "):

            path = command.removeprefix("create folder ").strip()

            if not path:
                return True, "Please provide a folder path, Boss."

            try:
                return True, FileManager.create_folder(path)

            except FileExistsError:
                return True, f"The folder already exists: {path}"

            except OSError as e:
                return True, f"I couldn't create that folder: {e}"


        if command.startswith("create file "):

            path = command.removeprefix("create file ").strip()

            if not path:
                return True, "Please provide a file path, Boss."

            try:
                return True, FileManager.create_file(path)

            except FileExistsError:
                return True, f"The file already exists: {path}"

            except OSError as e:
                return True, f"I couldn't create that file: {e}"
        
        
        

        # -------------------------
        # Apps / Browser
        # -------------------------

        verb, target = self.parser.parse(command)

        if verb:

            if AppLauncher.open_app(target):

                return True, f"Opening {target}."

            if Browser.open_website(target):

                return True, f"Opening {target}."

            return True, (
                f"Sorry Boss, I couldn't find {target}."
            )

        # -------------------------
        # AI fallback
        # -------------------------

        response = self.ai.ask(command)

        return True, response