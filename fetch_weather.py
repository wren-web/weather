import json, urllib.request, datetime

LAT, LON = 22.75675, 114.14879  # 东莞市凤岗镇（Open-Meteo 地理编码确认）
WMO = {0:"晴",1:"多云",2:"多云",3:"阴",45:"雾",48:"雾",51:"小雨",53:"小雨",55:"小雨",
56:"冻雨",57:"冻雨",61:"小雨",63:"中雨",65:"大雨",66:"冻雨",67:"冻雨",71:"小雪",73:"中雪",
75:"大雪",77:"雪",80:"阵雨",81:"阵雨",82:"暴雨",85:"阵雪",86:"阵雪",95:"雷阵雨",96:"雷阵雨",99:"雷阵雨"}
WD = ["周一","周二","周三","周四","周五","周六","周日"]

url = (f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}"
       "&daily=weather_code,temperature_2m_max,temperature_2m_min"
       "&timezone=Asia%2FShanghai&forecast_days=7")
req = urllib.request.Request(url, headers={"User-Agent":"curl/8"})
d = json.load(urllib.request.urlopen(req, timeout=20))["daily"]

days = []
for i, date in enumerate(d["time"]):
    dt = datetime.date.fromisoformat(date)
    code = d["weather_code"][i]
    days.append({"date": date, "weekday": WD[dt.weekday()], "code": code,
                 "text": WMO.get(code, "未知"),
                 "tmax": d["temperature_2m_max"][i], "tmin": d["temperature_2m_min"][i]})

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
payload = {"location": "广东省东莞市凤岗镇", "lat": LAT, "lon": LON,
           "updated_at": now.strftime("%Y-%m-%d %H:%M"), "tz": "Asia/Shanghai",
           "source": "Open-Meteo", "days": days}
s = json.dumps(payload, ensure_ascii=False, indent=1)
with open("weather.json", "w", encoding="utf-8") as f:
    f.write(s + "\n")
print(s)
print("written weather.json, bytes:", len(s.encode()))
