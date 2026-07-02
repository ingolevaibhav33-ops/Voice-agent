from typing import Optional

import speech_recognition as sr


def listen() -> Optional[str]:
    """
    Listen to the microphone and return recognized text.

    Returns None when speech could not be captured or recognized.
    """
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            # A short calibration helps reduce false recognitions from room noise.
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)

    except OSError as exc:
        print(f"Microphone error: {exc}")
        return None
    except Exception as exc:
        print(f"Could not access microphone: {exc}")
        return None

    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return None
    except sr.RequestError as exc:
        print(f"Speech recognition service error: {exc}")
        return None
