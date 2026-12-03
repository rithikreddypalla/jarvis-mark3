"""Runtime configuration, read from environment variables.

Nothing personal is stored in the code. Set these variables to customise the
assistant.

JARVIS_WAKE_WORD     word that starts a command, default "friday"
JARVIS_IGNORE_NAMES  comma separated names. When one is heard, the rest of the
                     sentence is ignored, so speech to other people is not
                     treated as a command. Default is empty.
JARVIS_FACE_NAMES    comma separated names for face ids 1, 2, 3, ... in the
                     order they were enrolled. Default is empty.
JARVIS_DEFAULT_CITY  city used for weather if the location cannot be detected
OPENWEATHER_API_KEY  OpenWeatherMap API key
"""
import os


def _csv(name):
    return [item.strip() for item in os.getenv(name, "").split(",") if item.strip()]


WAKE_WORD = os.getenv("JARVIS_WAKE_WORD", "friday").lower()
IGNORE_NAMES = [n.lower() for n in _csv("JARVIS_IGNORE_NAMES")]
FACE_NAMES = [""] + _csv("JARVIS_FACE_NAMES")   # index 0 is unused, ids start at 1
DEFAULT_CITY = os.getenv("JARVIS_DEFAULT_CITY", "London")
