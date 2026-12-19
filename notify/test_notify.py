import datetime as dt
import unittest

import notify


def data(temp=5.0, gust=10.0, code=3, rain=0.0, days=14, override=None):
    hourly = {k: [] for k in ("time", "temperature_2m", "wind_speed_10m", "wind_gusts_10m", "weather_code", "precipitation")}
    start = dt.datetime(2026, 1, 10)
    for i in range(days * 24):
        d, h = divmod(i, 24)
        v = dict(temperature_2m=temp, wind_speed_10m=8.0, wind_gusts_10m=gust, weather_code=code, precipitation=rain)
        v.update((override or (lambda d, h: {}))(d, h))
        hourly["time"].append((start + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:%M"))
        for k, x in v.items():
            hourly[k].append(x)
    return {"hourly": hourly}


MORNING, EVENING = dt.datetime(2026, 1, 10, 7), dt.datetime(2026, 1, 10, 19)


class Notify(unittest.TestCase):
    def test_calm_day_sends_exactly_one_weather_message(self):
        msgs = notify.build_messages(data(), MORNING, {})
        self.assertEqual(1, len(msgs))
        self.assertEqual("Couvert · 5° à 5°", msgs[0]["title"])
        self.assertIn("Pas de pluie.", msgs[0]["body"])
        self.assertEqual(3, msgs[0]["prio"])

    def test_weather_message_is_sent_once_a_day(self):
        state = {}
        notify.build_messages(data(), MORNING, state)
        self.assertEqual([], notify.build_messages(data(), MORNING, state))

    def test_hard_frost_today_is_urgent_and_says_to_cut_water(self):
        msgs = notify.build_messages(data(override=lambda d, h: {"temperature_2m": -12.0} if d == 0 else {}), MORNING, {})
        self.assertEqual(5, msgs[0]["prio"])
        self.assertIn("couper l'eau", msgs[0]["body"])

    def test_gusts_and_rain_today(self):
        msgs = notify.build_messages(data(override=lambda d, h: {"wind_gusts_10m": 70.0, "weather_code": 63, "precipitation": 1.0} if d == 0 and h >= 14 else {}), MORNING, {})
        self.assertTrue(msgs[0]["title"].startswith("Pluie"))
        self.assertIn("rentrer la chatte avant 13 h", msgs[0]["body"])
        self.assertIn("parapluie", msgs[0]["body"])
        self.assertTrue(notify.payload("t", msgs[0])["icon"].endswith("marmot-pluie.png"))

    def test_quiet_evening_sends_nothing(self):
        self.assertEqual([], notify.build_messages(data(), EVENING, {}))

    def test_evening_before_hard_frost(self):
        msgs = notify.build_messages(data(override=lambda d, h: {"temperature_2m": -12.0} if d == 1 else {}), EVENING, {})
        self.assertIn("Ce soir : couper l'eau", [m["title"] for m in msgs])

    def test_payload_carries_icon_and_actions(self):
        p = notify.payload("t", dict(title="é", body="b", tags="sunny", prio=3))
        self.assertTrue(p["icon"].endswith("icon-192.png"))
        self.assertEqual(["Ouvrir", "14 jours"], [a["label"] for a in p["actions"]])

    def test_night_run_is_delivered_at_seven(self):
        seven = dt.datetime(2026, 1, 10, 7)
        self.assertEqual(seven, notify.schedule(dt.datetime(2026, 1, 9, 21, 40), "morning"))
        self.assertEqual(seven, notify.schedule(dt.datetime(2026, 1, 10, 3), "morning"))
        late = dt.datetime(2026, 1, 10, 9)
        self.assertEqual(late, notify.schedule(late, "morning"))
        self.assertIsNone(notify.schedule(dt.datetime(2026, 1, 10, 13), "morning"))
        self.assertEqual("123", notify.payload("t", dict(title="a", body="b", tags="x", prio=3), 123.4)["delay"])

    def test_evening_run_is_delivered_at_six_pm_and_never_overnight(self):
        self.assertEqual(dt.datetime(2026, 1, 10, 18), notify.schedule(dt.datetime(2026, 1, 10, 15, 30), "evening"))
        self.assertIsNone(notify.schedule(dt.datetime(2026, 1, 11, 2), "evening"))


if __name__ == "__main__":
    unittest.main()
