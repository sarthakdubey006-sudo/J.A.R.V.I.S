import subprocess


class AppLauncher:

    APPS = {

        "chrome": "start chrome",
        "settings": "start ms-settings:",
        "calculator": "calc",
        "notepad": "notepad",
        "paint": "mspaint",

    }

    @classmethod
    def open_app(cls, app_name):

        app_name = app_name.lower().strip(" .,!?")

        if (app_name not in cls.APPS):
            return False

        subprocess.Popen(cls.APPS[app_name], shell=True)

        return True