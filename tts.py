import pyttsx3


# Initialize once so the assistant does not recreate the engine every response.
_engine = pyttsx3.init()


def speak(text: str) -> None:
    """Speak text aloud using the local text-to-speech engine."""
    if not text:
        return

    _engine.say(text)
    _engine.runAndWait()
