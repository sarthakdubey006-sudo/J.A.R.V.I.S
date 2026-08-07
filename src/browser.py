import webbrowser


class Browser:

    WEBSITES = {
        "youtube": "https://youtube.com",
        "google": "https://google.com",
        "github": "https://github.com",
        "chatgpt": "https://chatgpt.com",
        "gmail": "https://mail.google.com",
        "1tube": "1tube.org",
        "spotify": "https://open.spotify.com/",
        "music": "https://open.spotify.com/"
    }

    @classmethod
    def open_website(cls, website):

        website = website.lower().strip(" .,!?")

        if website not in cls.WEBSITES:
            return False

        webbrowser.open(cls.WEBSITES[website])

        return True