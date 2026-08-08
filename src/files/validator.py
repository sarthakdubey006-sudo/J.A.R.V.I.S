from pathlib import Path


class PathValidator:

    BLOCKED_PATHS = {
        Path("C:/Windows").resolve(),
        Path("C:/Program Files").resolve(),
        Path("C:/Program Files (x86)").resolve(),
        Path("C:/System Volume Information").resolve(),
    }

    @staticmethod
    def is_safe(path: str) -> bool:

        target = Path(path).expanduser().resolve()

        for blocked in PathValidator.BLOCKED_PATHS:

            if target == blocked or blocked in target.parents:
                return False

        return True