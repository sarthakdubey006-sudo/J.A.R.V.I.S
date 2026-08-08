import os
import subprocess
from pycaw.pycaw import AudioUtilities
import psutil
from PIL import ImageGrab
from datetime import datetime
import screen_brightness_control as sbc
import win32gui
import win32con


class SystemController:

    @staticmethod
    def lock():
        subprocess.run(
            ["rundll32.exe", "user32.dll,LockWorkStation"],
            check=True
        )
        return True

    @staticmethod
    def open_task_manager():
        subprocess.Popen(["taskmgr.exe"])
        return True

    @staticmethod
    def open_settings():
        os.startfile("ms-settings:")
        return True

    @staticmethod
    def _get_volume():

        device = AudioUtilities.GetSpeakers()

        return device.EndpointVolume

    @staticmethod
    def volume_up():

        volume = SystemController._get_volume()

        current = volume.GetMasterVolumeLevelScalar()

        new_volume = min(current + 0.10, 1.0)

        volume.SetMasterVolumeLevelScalar(new_volume, None)

        return True

    @staticmethod
    def volume_down():

        volume = SystemController._get_volume()

        current = volume.GetMasterVolumeLevelScalar()

        new_volume = max(current - 0.10, 0.0)

        volume.SetMasterVolumeLevelScalar(new_volume, None)

        return True

    @staticmethod
    def mute():

        volume = SystemController._get_volume()

        current_mute = volume.GetMute()

        volume.SetMute(not current_mute, None)

        return True
    @staticmethod
    def battery_status():

        battery = psutil.sensors_battery()

        if battery is None:
            return "Battery information is unavailable."

        percentage = round(battery.percent)

        if battery.power_plugged:
            status = "charging"
        else:
            status = "not charging"

        return f"Battery is at {percentage}% and {status}."
    @staticmethod
    def screenshot():

        pictures_folder = os.path.join(
            os.path.expanduser("~"),
            "Pictures",
            "J.A.R.V.I.S"
        )

        os.makedirs(pictures_folder, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        filename = f"screenshot_{timestamp}.png"

        path = os.path.join(pictures_folder, filename)

        image = ImageGrab.grab()

        image.save(path)

        return f"Screenshot saved as {path}."
    @staticmethod
    def brightness_up():

        current = sbc.get_brightness()

        if isinstance(current, list):
            current = current[0]

        new_brightness = min(current + 10, 100)

        sbc.set_brightness(new_brightness)

        return f"Brightness increased to {new_brightness}%."


    @staticmethod
    def brightness_down():

        current = sbc.get_brightness()

        if isinstance(current, list):
            current = current[0]

        new_brightness = max(current - 10, 0)

        sbc.set_brightness(new_brightness)

        return f"Brightness decreased to {new_brightness}%."


    @staticmethod
    def brightness_status():

        current = sbc.get_brightness()

        if isinstance(current, list):
            current = current[0]

        return f"Brightness is at {current}%."
    @staticmethod
    def minimize_window():

        hwnd = win32gui.GetForegroundWindow()

        if hwnd == 0:
            return "No active window found."

        win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)

        return "Active window minimized, Boss."


    @staticmethod
    def maximize_window():

        hwnd = win32gui.GetForegroundWindow()

        if hwnd == 0:
            return "No active window found."

        win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)

        return "Active window maximized, Boss."
    @staticmethod
    def close_window():

        hwnd = win32gui.GetForegroundWindow()

        if hwnd == 0:
            return "No active window found."

        window_title = win32gui.GetWindowText(hwnd)

        if not window_title:
            return "The active window cannot be identified."

        win32gui.PostMessage(
            hwnd,
            win32con.WM_CLOSE,
            0,
            0
        )

        return f"Closed {window_title}."