# weather

ESP32-C3 墨水屏天气数据服务：广东省东莞市凤岗镇未来 7 天预报。
每天北京时间 08:00 由 GitHub Actions 自动更新（电脑关机不影响）。

## 固定下载地址

https://raw.githubusercontent.com/wren-web/weather/main/weather.json

## 数据格式（JSON）

- `location`：广东省东莞市凤岗镇
- `lat` / `lon`：22.75675 / 114.14879（凤岗镇坐标，网格预报）
- `updated_at`：更新时间（北京时间，如 2026-12-09 15:10）
- `source`：Open-Meteo
- `days`：7 天数组，每天含 `date`、`weekday`（周X）、`code`（WMO 代码）、`text`（中文天气）、`tmax`、`tmin`（℃）

## 固件对接约定

- 定时 GET 上面的地址，HTTP 200 才解析并刷新显示
- 下载或解析失败时保留上一版内容，不清屏
- 数据源 Open-Meteo 免费、无需密钥、无需注册
