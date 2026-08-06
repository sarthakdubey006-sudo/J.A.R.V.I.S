class CommandParser:

    VERBS = {
        "open",
        "launch",
        "run",
        "start",
    }

    FILLER_WORDS = {
        "please",
        "can",
        "could",
        "would",
        "you",
        "me",
        "the",
        "a",
        "an",
        "for",
        "to",
    }

    def parse(self, command: str):

        words = command.lower().split()

        cleaned = []

        for word in words:

            word = word.strip(".,!?")

            if word not in self.FILLER_WORDS:

                cleaned.append(word)

        if not cleaned:
            return None, None

        verb = None

        target = []

        for word in cleaned:

            if verb is None and word in self.VERBS:

                verb = word

            elif verb is not None:

                target.append(word)

        return verb, " ".join(target)