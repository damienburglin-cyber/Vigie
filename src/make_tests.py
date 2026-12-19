# Pages de test hors ligne (non versionnées, src/test-*.html) :
# - test-real : vraies prévisions ;
# - test-synth : gel fort, rafales et canicule injectés, arrosage forcé.
import copy, datetime, json, pathlib, urllib.request
root = pathlib.Path(__file__).resolve().parent.parent
BASE = ("https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s&timezone=Europe%%2FParis&forecast_days=14"
        "&hourly=temperature_2m,apparent_temperature,wind_speed_10m,wind_gusts_10m,wind_direction_10m,weather_code,precipitation,precipitation_probability"
        "&current=temperature_2m,apparent_temperature,weather_code,wind_speed_10m,wind_gusts_10m,wind_direction_10m,is_day")
get = lambda u: json.load(urllib.request.urlopen(u, timeout=30))
main = get(BASE % (47.639, 7.1127) + "&daily=precipitation_sum,et0_fao_evapotranspiration&past_days=14")
cities = get(BASE % ("48.8566,48.3904", "2.3522,-4.4861"))
src = (root / "index.html").read_text(encoding="utf-8")

def write(name, data, pre=""):
    stub = "<script>%swindow.fetch=async u=>({ok:true,json:async()=>String(u).includes('latitude=48.8566')?%s:%s});</script>" % (pre, json.dumps(cities), json.dumps(data))
    (root / "src" / name).write_text(src.replace('<script type="text/markdown"', stub + '<script type="text/markdown"', 1), encoding="utf-8")

write("test-real.html", main)

s = copy.deepcopy(main); H = s["hourly"]; s["current"] = None
today = datetime.date.today()
for i, t in enumerate(H["time"]):
    day = (datetime.date.fromisoformat(t[:10]) - today).days; hr = int(t[11:13])
    if day in (0, 1): H["temperature_2m"][i] = -12 + abs(hr - 4) * 0.5
    if day in (0, 4): H["wind_gusts_10m"][i] = 65 if 14 <= hr <= 20 else 20; H["weather_code"][i] = 63; H["precipitation"][i] = 0.6
    if day in (9, 10): H["temperature_2m"][i] = 16 + 18 * max(0, 1 - abs(hr - 16) / 10)
D = s["daily"]
for k in range(len(D["time"])):
    D["et0_fao_evapotranspiration"][k] = 5.0; D["precipitation_sum"][k] = 0.0
write("test-synth.html", s, "window.VIGIE_FORCE_SEASON=true;")
print("tests ok")
