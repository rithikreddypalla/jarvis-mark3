"""Tests for the weather module with the network and IP lookup mocked."""
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from jarvis_modules import weather as wx  # noqa: E402

OK = {"cod": 200, "main": {"temp": 300.15, "humidity": 40},
      "weather": [{"description": "clear sky"}]}


class Weather(unittest.TestCase):
    def test_missing_key(self):
        with mock.patch.object(wx, "OPENWEATHER_API_KEY", ""):
            self.assertIn("not configured", wx.weather())

    def test_report_for_given_city(self):
        with mock.patch.object(wx, "OPENWEATHER_API_KEY", "k"), \
             mock.patch.object(wx.requests, "get") as get:
            get.return_value.json.return_value = OK
            text = wx.weather("Paris")
        self.assertIn("Paris", text)
        self.assertIn("27 degrees", text)          # 300.15 K
        self.assertIn("clear sky", text)
        self.assertEqual(get.call_args.kwargs["params"]["q"], "Paris")

    def test_detected_city_then_default(self):
        with mock.patch.object(wx, "OPENWEATHER_API_KEY", "k"), \
             mock.patch.object(wx, "detect_city", return_value=None), \
             mock.patch.object(wx, "DEFAULT_CITY", "Oslo"), \
             mock.patch.object(wx.requests, "get") as get:
            get.return_value.json.return_value = OK
            self.assertIn("Oslo", wx.weather())

    def test_city_not_found(self):
        with mock.patch.object(wx, "OPENWEATHER_API_KEY", "k"), \
             mock.patch.object(wx.requests, "get") as get:
            get.return_value.json.return_value = {"cod": "404"}
            self.assertIn("not found", wx.weather("Nowhere"))

    def test_network_error(self):
        with mock.patch.object(wx, "OPENWEATHER_API_KEY", "k"), \
             mock.patch.object(wx.requests, "get", side_effect=wx.requests.ConnectionError):
            self.assertIn("right now", wx.weather("Paris"))


if __name__ == "__main__":
    unittest.main()
