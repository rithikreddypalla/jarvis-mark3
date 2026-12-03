"""Tests for the command routing in jarvis.py.

Hardware and network modules (microphone, camera, IBM, YouTube) are replaced
with stubs, so these tests run anywhere with only the standard library.
"""
import os
import sys
import types
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


_STUBBED = []


def _stub(name, **attrs):
    _STUBBED.append(name)
    module = types.ModuleType(name)
    module.__dict__.update(attrs)
    sys.modules[name] = module


_stub("pyautogui", press=mock.Mock())
_stub("jarvis_modules.voice", take_voice=mock.Mock())
_stub("jarvis_modules.tts", tts=mock.Mock())
_stub("jarvis_modules.web", wiki_search=mock.Mock(), joke=mock.Mock(), date=mock.Mock())
_stub("jarvis_modules.weather", weather=mock.Mock())
_stub("jarvis_modules.ibm_assistant", talkibm=mock.Mock())
_stub("jarvis_modules.face", save_face=mock.Mock(), train=mock.Mock(), recog=mock.Mock())
_stub("jarvis_modules.media", songs=mock.Mock())

import jarvis  # noqa: E402

# jarvis keeps its own references, so drop the stubs for other test modules
for _name in _STUBBED:
    sys.modules.pop(_name, None)


class CommandRouting(unittest.TestCase):
    def setUp(self):
        names = ["songs", "wiki_search", "tts", "joke", "date", "weather", "talkibm"]
        self.m = {}
        for n in names:
            patcher = mock.patch.object(jarvis, n)
            self.m[n] = patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch.object(jarvis.pyautogui, "press")
        self.press = patcher.start()
        self.addCleanup(patcher.stop)

    def test_play_runs_song_only(self):
        self.assertTrue(jarvis.handle_command("play thunder"))
        self.m["songs"].assert_called_once_with("thunder")
        self.m["talkibm"].assert_not_called()

    def test_youtube_runs_song_only(self):
        jarvis.handle_command("youtube thunder")
        self.m["songs"].assert_called_once_with("thunder")
        self.m["talkibm"].assert_not_called()

    def test_wikipedia_uses_clean_query(self):
        self.m["wiki_search"].return_value = "summary"
        jarvis.handle_command("wikipedia einstein")
        self.m["wiki_search"].assert_called_once_with("einstein")
        self.m["tts"].assert_called_once_with("summary")

    def test_wiki_and_define(self):
        jarvis.handle_command("wiki newton")
        self.m["wiki_search"].assert_called_with("newton")
        jarvis.handle_command("define entropy")
        self.m["wiki_search"].assert_called_with("entropy")
        self.m["talkibm"].assert_not_called()

    def test_joke_date_time_weather(self):
        jarvis.handle_command("tell me a joke")
        self.m["joke"].assert_called_once()
        jarvis.handle_command("what is the date")
        self.m["date"].assert_called_with(1)
        jarvis.handle_command("what time is it")
        self.m["date"].assert_called_with(2)
        jarvis.handle_command("weather")
        self.m["weather"].assert_called_once()
        self.m["talkibm"].assert_not_called()

    def test_shutdown_stops_the_loop(self):
        self.assertFalse(jarvis.handle_command("shutdown"))
        self.press.assert_called_once_with("esc")

    def test_unknown_goes_to_assistant(self):
        self.m["talkibm"].return_value = "hello there"
        self.assertTrue(jarvis.handle_command("how are you"))
        self.m["talkibm"].assert_called_once_with("how are you")
        self.m["tts"].assert_called_once_with("hello there")

    def test_assistant_silence_marker(self):
        self.m["talkibm"].return_value = "9"
        jarvis.handle_command("mumble")
        self.m["tts"].assert_not_called()


if __name__ == "__main__":
    unittest.main()
