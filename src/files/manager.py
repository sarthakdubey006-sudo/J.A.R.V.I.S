from pathlib import Path

from src.files.validator import PathValidator


class FileManager:

    @staticmethod
    def create_folder(path: str) -> str:

        folder = Path(path).expanduser()

        if not PathValidator.is_safe(folder):
            return "I can't create folders in that protected location, Boss."

        folder.mkdir(parents=True, exist_ok=False)

        return f"Folder created: {folder}"

    @staticmethod
    def create_file(path: str) -> str:

        file = Path(path).expanduser()

        if not PathValidator.is_safe(file):
            return "I can't create files in that protected location, Boss."

        file.parent.mkdir(parents=True, exist_ok=True)

        file.touch(exist_ok=False)

        return f"File created: {file}"