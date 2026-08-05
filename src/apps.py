import subprocess


class AppLauncher:

    @staticmethod
    def open_chrome():
        subprocess.Popen("start chrome", shell=True)

    @staticmethod
    def open_settings():
        subprocess.Popen("start ms-settings:", shell=True)

    @staticmethod
    def open_calculator():
        subprocess.Popen("calc", shell=True)

    @staticmethod
    def open_notepad():
        subprocess.Popen("notepad", shell=True)